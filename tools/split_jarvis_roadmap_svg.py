#!/usr/bin/env python3
"""Split the tall public Jarvis roadmap SVG into GitHub-sized pages.

The canonical roadmap SVG is intentionally kept intact for provenance, but its
60k-pixel height and multi-megabyte payload are a poor README rendering target.
This deterministic projection preserves the source coordinates, moves each
vertical window into a small self-contained SVG, and keeps a small overlap so a
row at a page boundary is not clipped.
"""

from __future__ import annotations

import argparse
import copy
import math
import re
import unicodedata
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path


SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)
TRANSLATE_RE = re.compile(r"translate\(\s*[-+0-9.eE]+(?:\s*[, ]\s*)([-+0-9.eE]+)")
DEFAULT_PAGE_HEIGHT = 1000
DEFAULT_OVERLAP = 30
DEFAULT_CONTENT_Y_SCALE = 1.1
PREVIEW_DIRECTORY_NAME = "roadmap-pages"
CHAPTER_DIRECTORY_NAME = "roadmap-chapters"
CHAPTER_INDEX_NAME = "roadmap-chapters.md"
NODE_GRAPH_DIRECTORY_NAME = "roadmap-node-graphs"
CHAPTER_TABLE_START = "<!-- generated:roadmap-chapter-table:start -->"
CHAPTER_TABLE_END = "<!-- generated:roadmap-chapter-table:end -->"

STATUS_SYMBOLS = {
    "report-icon-complete": "✅",
    "report-icon-evidence": "📄",
    "report-icon-progress": "🕒",
    "report-icon-planned": "❔",
    "report-icon-blocked": "❌",
}

FALLBACK_STATUS_LEGEND = (
    ("✅", "Ověřeno", "Ověřený stav; ověřovací brána byla uzavřena."),
    ("📄", "Implementováno – neověřeno", "Implementace je uvedená, ale ověřovací brána ještě není uzavřená."),
    ("🕒", "Rozpracováno", "Práce pokračuje; stav není uzavřený."),
    ("❔", "Architektura", "Jde o architektonický plán; implementace ještě není deklarovaná."),
    ("❌", "Blokováno", "Stav je odmítnutý nebo blokovaný."),
)


@dataclass(frozen=True)
class RoadmapCut:
    cut_id: str
    description: str
    status: str
    source: str
    source_y: float


@dataclass(frozen=True)
class RoadmapNode:
    node_id: str
    title: str
    description: str
    summary: str
    status: str
    source_y: float
    source_page: int
    cuts: tuple[RoadmapCut, ...]


@dataclass(frozen=True)
class RoadmapChapter:
    chapter_id: str
    title: str
    description: str
    summary: str
    source_y: float
    source_page: int
    nodes: tuple[RoadmapNode, ...]

# GitHub scales a tall SVG to the width of the preview pane.  The source
# roadmap was designed for a much larger canvas, so its 12px body text becomes
# unreadable in that preview.  Increase the type slightly and give each source
# row more vertical room.  The vertical scale is intentionally separate from
# the horizontal geometry: the graph stays the same width, while text and row
# spacing become legible at the normal GitHub preview size.
READABILITY_STYLE = """
/* GitHub preview readability overrides. */
.title { font-size: 30px; }
.subtitle { font-size: 18px; }
.label { font-size: 18px; font-weight: 600; }
.value { font-size: 18px; }
.small { font-size: 16px; }
.state-label { font-size: 16px; }
.change { font-size: 15px; }
.roadmap-note { font-size: 16px; }
.roadmap-group-chip-label { font-size: 13px; }
.history-cell-label { font-size: 12px; }
.report-icon-glyph { font-size: 16px; }
"""


def _number(value: str | None, default: float = 0.0) -> float:
    try:
        return float(value) if value is not None else default
    except (TypeError, ValueError):
        return default


def _tag(element: ET.Element) -> str:
    return element.tag.rsplit("}", 1)[-1]


def element_y_range(element: ET.Element) -> tuple[float, float] | None:
    """Return a conservative source-coordinate vertical range for one node."""

    tag = _tag(element)
    if tag == "rect":
        y = _number(element.get("y"))
        return y, y + max(0.0, _number(element.get("height")))
    if tag == "text":
        y = _number(element.get("y"))
        return y - 22.0, y + 6.0
    if tag == "circle":
        cy = _number(element.get("cy"))
        radius = abs(_number(element.get("r"), 10.0))
        return cy - radius, cy + radius
    if tag == "g":
        match = TRANSLATE_RE.search(element.get("transform", ""))
        if match:
            y = _number(match.group(1))
            # Report icons are centred at the translated origin.  Twenty px is
            # deliberately conservative for the largest icon and its stroke.
            return y - 24.0, y + 24.0

    values: list[float] = []
    for key in ("y", "cy", "y1", "y2"):
        if key in element.attrib:
            values.append(_number(element.attrib[key]))
    if values:
        return min(values) - 4.0, max(values) + 4.0
    return None


def _intersects(bounds: tuple[float, float] | None, start: float, end: float) -> bool:
    return bounds is None or bounds[1] >= start and bounds[0] <= end


def _element_text(element: ET.Element) -> str:
    return " ".join("".join(element.itertext()).split())


def _class_tokens(element: ET.Element) -> set[str]:
    return set((element.get("class") or "").split())


def _child_title(element: ET.Element) -> str:
    return next(
        (_element_text(child) for child in element if _tag(child) == "title"),
        "",
    )


def _strip_prefix(value: str, prefix: str) -> str:
    return value[len(prefix):].strip() if value.startswith(prefix) else value.strip()


def _markdown_cell(value: str) -> str:
    return " ".join(value.replace("|", "\\|").split())


def _status_from_aria(aria_label: str) -> str:
    return aria_label.split(":", 1)[0].strip()


def _status_legend(root: ET.Element) -> tuple[tuple[str, str, str], ...]:
    """Extract the canonical status legend from the SVG's accessible icons."""

    legend: dict[str, tuple[str, str, str]] = {}
    for element in root:
        if _tag(element) != "g":
            continue
        icon_class = next(
            (
                token
                for token in _class_tokens(element)
                if token in STATUS_SYMBOLS
            ),
            None,
        )
        aria_label = element.get("aria-label", "").strip()
        if icon_class is None or not aria_label or icon_class in legend:
            continue
        label, separator, meaning = aria_label.partition(":")
        legend[icon_class] = (
            STATUS_SYMBOLS[icon_class],
            label.strip() if separator else aria_label,
            meaning.strip() if separator else aria_label,
        )

    ordered = [legend[name] for name in STATUS_SYMBOLS if name in legend]
    if len(ordered) == len(STATUS_SYMBOLS):
        return tuple(ordered)
    return FALLBACK_STATUS_LEGEND


def _slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_value = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_value.lower()).strip("-")
    return slug or "chapter"


def _safe_filename(value: str) -> str:
    filename = re.sub(r"[^A-Za-z0-9._-]+", "-", value).strip(".-")
    return filename or "node"


def _node_section_end(children: list[ET.Element], start: int) -> int:
    for index in range(start + 1, len(children)):
        element = children[index]
        if _tag(element) == "rect" and element.get("data-source-chapter-id"):
            return index
    return len(children)


def _row_section_end(
    children: list[ET.Element],
    start: int,
    end: int,
) -> int:
    for index in range(start + 1, end):
        element = children[index]
        if _tag(element) == "rect" and "roadmap-item-row" in _class_tokens(element):
            return index
    return end


def _cut_from_row(
    children: list[ET.Element],
    start: int,
    end: int,
) -> RoadmapCut:
    row = children[start]
    cut_id = ""
    description_parts: list[str] = []
    status = ""
    aria_label = ""
    for element in children[start + 1:end]:
        if _tag(element) == "text":
            value = _element_text(element)
            x = element.get("x")
            classes = _class_tokens(element)
            if "label" in classes and not cut_id:
                cut_id = value
            elif "small" in classes and x == "168.0":
                description_parts.append(value)
            elif "small" in classes and x == "1420.0" and not status:
                status = value
        elif _tag(element) == "g" and not aria_label:
            aria_label = element.get("aria-label", "").strip()

    if not status and aria_label:
        status = _status_from_aria(aria_label)
    source = _strip_prefix(_child_title(row), "Technický podklad řezu:")
    return RoadmapCut(
        cut_id=cut_id,
        description=" ".join(description_parts),
        status=status,
        source=source,
        source_y=_number(row.get("y")),
    )


def extract_chapters(
    source: Path,
    *,
    page_height: int = DEFAULT_PAGE_HEIGHT,
) -> tuple[list[RoadmapChapter], tuple[tuple[str, str, str], ...]]:
    """Extract the seven roadmap chapters, their 93 nodes and their cuts."""

    if page_height <= 0:
        raise ValueError("page_height must be positive")
    root = ET.parse(source).getroot()
    children = list(root)
    chapters: list[RoadmapChapter] = []
    group_starts = [
        index
        for index, element in enumerate(children)
        if _tag(element) == "rect"
        and "roadmap-group-header" in _class_tokens(element)
    ]
    for group_number, group_start in enumerate(group_starts):
        group_end = (
            group_starts[group_number + 1]
            if group_number + 1 < len(group_starts)
            else len(children)
        )
        group_header = children[group_start]
        title = ""
        summary_parts: list[str] = []
        node_starts: list[int] = []
        for index in range(group_start + 1, group_end):
            element = children[index]
            if _tag(element) == "rect" and element.get("data-source-chapter-id"):
                node_starts.append(index)
                continue
            if node_starts:
                continue
            if _tag(element) != "text":
                continue
            value = _element_text(element)
            classes = _class_tokens(element)
            if "label" in classes and not title:
                title = value
            elif (
                "small" in classes
                and element.get("x") in {"1420.0", "1422.0"}
                and not summary_parts
            ):
                summary_parts.append(value)

        nodes: list[RoadmapNode] = []
        for node_start in node_starts:
            node_end = _node_section_end(children, node_start)
            header = children[node_start]
            node_id = header.get("data-source-chapter-id", "")
            header_end = node_end
            for index in range(node_start + 1, node_end):
                if _tag(children[index]) == "rect" and "roadmap-item-row" in _class_tokens(children[index]):
                    header_end = index
                    break
            description = ""
            node_summary_parts: list[str] = []
            node_aria_label = ""
            for element in children[node_start + 1:header_end]:
                if _tag(element) == "text":
                    value = _element_text(element)
                    if "small" in _class_tokens(element) and element.get("x") == "80.0" and not description:
                        description = re.sub(
                            rf"^Uzel\s+{re.escape(node_id)}\s*[—–·:-]\s*",
                            "",
                            value,
                        )
                    elif "small" in _class_tokens(element) and element.get("x") == "1420.0":
                        node_summary_parts.append(value)
                elif _tag(element) == "g" and not node_aria_label:
                    node_aria_label = element.get("aria-label", "").strip()
            node_summary = " ".join(node_summary_parts)
            node_status = (
                node_summary.rsplit("·", 1)[-1].strip()
                if node_summary
                else _status_from_aria(node_aria_label)
            )
            node_title = _strip_prefix(_child_title(header), "Zdrojový název kapitoly:")
            node_title = re.sub(
                rf"^{re.escape(node_id)}\s*[—–·:-]\s*",
                "",
                node_title,
            )
            cuts = tuple(
                _cut_from_row(
                    children,
                    index,
                    _row_section_end(children, index, node_end),
                )
                for index in range(node_start + 1, node_end)
                if _tag(children[index]) == "rect"
                and "roadmap-item-row" in _class_tokens(children[index])
            )
            node_source_y = _number(header.get("y"))
            nodes.append(
                RoadmapNode(
                    node_id=node_id,
                    title=node_title,
                    description=description,
                    summary=node_summary,
                    status=node_status,
                    source_y=node_source_y,
                    source_page=max(1, int(node_source_y // page_height) + 1),
                    cuts=cuts,
                )
            )

        title = title or f"Kapitola {group_number + 1}"
        summary = " ".join(summary_parts)
        source_y = _number(group_header.get("y"))
        cut_count = sum(len(node.cuts) for node in nodes)
        chapters.append(
            RoadmapChapter(
                chapter_id=_slugify(title),
                title=title,
                description=(
                    f"Kapitola obsahuje {len(nodes)} uzlů a {cut_count} řezů "
                    "kanonické roadmapy."
                ),
                summary=summary,
                source_y=source_y,
                source_page=max(1, int(source_y // page_height) + 1),
                nodes=tuple(nodes),
            )
        )
    return chapters, _status_legend(root)


def _make_text(text: str, *, x: float, y: float, class_name: str = "title") -> ET.Element:
    element = ET.Element(
        f"{{{SVG_NS}}}text",
        {"class": class_name, "x": f"{x:.1f}", "y": f"{y:.1f}"},
    )
    element.text = text
    return element


def split_svg(
    source: Path,
    *,
    page_height: int = DEFAULT_PAGE_HEIGHT,
    overlap: int = DEFAULT_OVERLAP,
    content_y_scale: float = DEFAULT_CONTENT_Y_SCALE,
) -> list[tuple[str, str]]:
    if page_height <= 0:
        raise ValueError("page_height must be positive")
    if overlap < 0 or overlap >= page_height:
        raise ValueError("overlap must be >= 0 and smaller than page_height")
    if content_y_scale <= 0:
        raise ValueError("content_y_scale must be positive")

    root = ET.parse(source).getroot()
    view_box = root.get("viewBox", "").split()
    if len(view_box) != 4:
        raise ValueError("roadmap SVG must have a four-value viewBox")
    width = _number(view_box[2], 1480.0)
    total_height = _number(view_box[3])
    if total_height <= 0:
        raise ValueError("roadmap SVG height must be positive")

    pages = int(math.ceil(total_height / page_height))
    children = list(root)
    style = next((copy.deepcopy(node) for node in children if _tag(node) == "style"), None)
    if style is None:
        raise ValueError("roadmap SVG must contain a style element")
    style.text = (style.text or "") + READABILITY_STYLE

    outputs: list[tuple[str, str]] = []
    for page_index in range(pages):
        start = max(0.0, page_index * page_height - (overlap if page_index else 0))
        end = min(total_height, (page_index + 1) * page_height + (overlap if page_index + 1 < pages else 0))
        content_height = end - start
        margin = 72.0
        page_total_height = content_height * content_y_scale + margin
        page_root = ET.Element(
            f"{{{SVG_NS}}}svg",
            {
                "role": "img",
                "aria-labelledby": "svg-title svg-desc",
                "viewBox": f"0 0 {width:.1f} {page_total_height:.1f}",
                "width": f"{width:.1f}",
                "height": f"{page_total_height:.1f}",
            },
        )
        title = ET.SubElement(page_root, f"{{{SVG_NS}}}title", {"id": "svg-title"})
        title.text = f"Jarvis roadmap page {page_index + 1} of {pages}"
        desc = ET.SubElement(page_root, f"{{{SVG_NS}}}desc", {"id": "svg-desc"})
        desc.text = (
            f"Public roadmap projection, source coordinates {start:.0f}–{end:.0f}; "
            "the original full SVG remains the provenance source."
        )
        page_root.append(style)
        ET.SubElement(page_root, f"{{{SVG_NS}}}rect", {
            "class": "background", "x": "0", "y": "0",
            "width": f"{width:.1f}", "height": f"{page_total_height:.1f}",
        })
        page_root.append(_make_text(
            f"Roadmap page {page_index + 1}/{pages} · source y={start:.0f}–{end:.0f}",
            x=42.0, y=38.0, class_name="title",
        ))
        group = ET.SubElement(page_root, f"{{{SVG_NS}}}g", {
            "transform": (
                f"translate(0 {margin - start * content_y_scale:.1f}) "
                f"scale(1 {content_y_scale:g})"
            ),
        })
        for node in children:
            if _tag(node) in {"title", "desc", "style"}:
                continue
            if _tag(node) == "rect" and node.get("class") == "background":
                continue
            if _intersects(element_y_range(node), start, end):
                group.append(copy.deepcopy(node))
        output = ET.tostring(page_root, encoding="unicode") + "\n"
        outputs.append((f"roadmap-editions-{page_index + 1:02d}.svg", output))
    return outputs


NODE_GRAPH_SCALE_Y = 1.25
NODE_GRAPH_STYLE = """
/* One-node graph readability overrides. */
.title { font-size: 28px; }
.node-graph-caption { font-size: 18px; fill: var(--muted); }
.label { font-size: 18px; font-weight: 600; }
.small { font-size: 16px; }
.history-cell-label { font-size: 13px; }
"""


def split_node_graphs(
    source: Path,
    chapters: list[RoadmapChapter],
    *,
    content_y_scale: float = NODE_GRAPH_SCALE_Y,
) -> list[tuple[str, str]]:
    """Create one self-contained graph for each node and all of its cuts."""

    if content_y_scale <= 0:
        raise ValueError("content_y_scale must be positive")
    root = ET.parse(source).getroot()
    view_box = root.get("viewBox", "").split()
    if len(view_box) != 4:
        raise ValueError("roadmap SVG must have a four-value viewBox")
    width = _number(view_box[2], 1480.0)
    children = list(root)
    style = next((copy.deepcopy(node) for node in children if _tag(node) == "style"), None)
    if style is None:
        raise ValueError("roadmap SVG must contain a style element")
    style.text = (style.text or "") + READABILITY_STYLE + NODE_GRAPH_STYLE

    metadata = {
        node.node_id: node
        for chapter in chapters
        for node in chapter.nodes
    }
    outputs: list[tuple[str, str]] = []
    for node_start, element in enumerate(children):
        if _tag(element) != "rect" or not element.get("data-source-chapter-id"):
            continue
        node_id = element.get("data-source-chapter-id", "")
        node = metadata[node_id]
        node_end = _node_section_end(children, node_start)
        node_elements = children[node_start:node_end]
        bounds = [
            bounds
            for child in node_elements
            if (bounds := element_y_range(child)) is not None
        ]
        if not bounds:
            continue
        start = min(bound[0] for bound in bounds)
        end = max(bound[1] for bound in bounds)
        margin_top = 86.0
        margin_bottom = 30.0
        graph_height = (end - start) * content_y_scale + margin_top + margin_bottom
        graph_root = ET.Element(
            f"{{{SVG_NS}}}svg",
            {
                "role": "img",
                "aria-labelledby": "node-title node-desc",
                "viewBox": f"0 0 {width:.1f} {graph_height:.1f}",
                "width": f"{width:.1f}",
                "height": f"{graph_height:.1f}",
            },
        )
        title = ET.SubElement(graph_root, f"{{{SVG_NS}}}title", {"id": "node-title"})
        title.text = f"Jarvis node {node.node_id} — {node.title}"
        desc = ET.SubElement(graph_root, f"{{{SVG_NS}}}desc", {"id": "node-desc"})
        desc.text = (
            f"Node {node.node_id} with {len(node.cuts)} roadmap cuts; "
            "history runs from older to newer snapshots."
        )
        graph_root.append(copy.deepcopy(style))
        ET.SubElement(graph_root, f"{{{SVG_NS}}}rect", {
            "class": "background",
            "x": "0",
            "y": "0",
            "width": f"{width:.1f}",
            "height": f"{graph_height:.1f}",
        })
        graph_root.append(_make_text(
            f"{node.node_id} — {node.title}",
            x=42.0,
            y=34.0,
            class_name="title",
        ))
        graph_root.append(_make_text(
            f"Historie řezů: starší → novější · {len(node.cuts)} řezů",
            x=42.0,
            y=62.0,
            class_name="node-graph-caption",
        ))
        group = ET.SubElement(graph_root, f"{{{SVG_NS}}}g", {
            "transform": (
                f"translate(0 {margin_top - start * content_y_scale:.1f}) "
                f"scale(1 {content_y_scale:g})"
            ),
        })
        for child in node_elements:
            if _tag(child) in {"title", "desc", "style"}:
                continue
            if _tag(child) == "rect" and child.get("class") == "background":
                continue
            group.append(copy.deepcopy(child))
        output = ET.tostring(graph_root, encoding="unicode") + "\n"
        outputs.append((
            f"{NODE_GRAPH_DIRECTORY_NAME}/{_safe_filename(node.node_id)}.svg",
            output,
        ))
    return outputs


def _preview_text(svg_name: str, page_number: int, page_count: int) -> str:
    """Return a GitHub Markdown wrapper that renders one SVG at full width."""

    return (
        f"# Jarvis roadmap — page {page_number:02d} of {page_count}\n\n"
        "[Back to the roadmap graph index](../roadmap-graphs.md) · "
        f"[Open the source SVG](../{svg_name})\n\n"
        f"![Jarvis roadmap page {page_number:02d} — full-width preview](../{svg_name})\n"
    )


def _node_graph_path(node: RoadmapNode) -> str:
    return f"{NODE_GRAPH_DIRECTORY_NAME}/{_safe_filename(node.node_id)}.svg"


def _chapter_markdown(
    chapter: RoadmapChapter,
    *,
    chapter_number: int,
    chapter_total: int,
    legend: tuple[tuple[str, str, str], ...],
) -> str:
    """Render one real roadmap chapter with one displayed graph per node."""

    source_svg = f"roadmap-editions-{chapter.source_page:02d}.svg"
    source_preview = f"roadmap-pages/roadmap-editions-{chapter.source_page:02d}.md"
    cut_count = sum(len(node.cuts) for node in chapter.nodes)
    lines = [
        f"# Kapitola {chapter_number}: {chapter.title}",
        "",
        f"- **Popis kapitoly:** {_markdown_cell(chapter.description)}",
        f"- **Souhrn kapitoly:** {_markdown_cell(chapter.summary)}",
        f"- **Uzlů:** {len(chapter.nodes)}",
        f"- **Řezů:** {cut_count}",
        "",
        f"[Zpět na index kapitol](../{CHAPTER_INDEX_NAME}) · "
        f"[Čitelný grafický náhled strany {chapter.source_page}](../{source_preview}) · "
        f"[Zdrojové SVG](../{source_svg})",
        "",
        "## Legenda stavů",
        "",
        "| Značka | Stav | Význam |",
        "| --- | --- | --- |",
    ]
    lines.extend(
        f"| {symbol} | {_markdown_cell(label)} | {_markdown_cell(meaning)} |"
        for symbol, label, meaning in legend
    )
    lines.extend(
        [
            "",
            "## Uzly kapitoly",
            "",
            f"Toto je kapitola {chapter_number} z {chapter_total}; každý uzel má "
            "vlastní graf se všemi svými řezy.",
            "",
            "| Uzel | Popis | Stav | Řezy | Graf |",
            "| --- | --- | --- | ---: | --- |",
        ]
    )
    if chapter.nodes:
        lines.extend(
            f"| {_markdown_cell(node.node_id)} | {_markdown_cell(node.description)} | "
            f"{_markdown_cell(node.status)} | {len(node.cuts)} | "
            f"[Zobrazit graf](../{_node_graph_path(node)}) |"
            for node in chapter.nodes
        )
    else:
        lines.append("| — | Kapitola zatím nemá rozepsané uzly. | — | 0 | — |")
    for node in chapter.nodes:
        graph_path = _node_graph_path(node)
        lines.extend(
            [
                "",
                f"## Uzel {node.node_id} — {node.title}",
                "",
                f"- **Popis uzlu:** {_markdown_cell(node.description)}",
                f"- **Stav uzlu:** {_markdown_cell(node.status)}",
                f"- **Souhrn uzlu:** {_markdown_cell(node.summary)}",
                f"- **Počet řezů:** {len(node.cuts)}",
                "",
                f"![Graf uzlu {node.node_id} — {_markdown_cell(node.title)}](../{graph_path})",
                "",
                f"[Otevřít samostatný SVG graf uzlu](../{graph_path})",
            ]
        )
    lines.append("")
    return "\n".join(lines)


def _chapter_index_text(
    chapters: list[RoadmapChapter],
    legend: tuple[tuple[str, str, str], ...],
) -> str:
    node_count = sum(len(chapter.nodes) for chapter in chapters)
    cut_count = sum(len(node.cuts) for chapter in chapters for node in chapter.nodes)
    formatted_cut_count = f"{cut_count:,}".replace(",", " ")
    lines = [
        "# Kapitoly roadmapy Jarvise",
        "",
        f"Kanonická roadmapa má {len(chapters)} kapitol, {node_count} uzlů a "
        f"{formatted_cut_count} řezů. "
        "Každá kapitola má vlastní Markdown; každý uzel v něm má popis a "
        "zobrazený graf obsahující uzel i všechny jeho řezy.",
        "",
        "## Legenda stavů",
        "",
        "| Značka | Stav | Význam |",
        "| --- | --- | --- |",
    ]
    lines.extend(
        f"| {symbol} | {_markdown_cell(label)} | {_markdown_cell(meaning)} |"
        for symbol, label, meaning in legend
    )
    lines.extend(
        [
            "",
            "## Seznam kapitol",
            "",
            "| # | Kapitola | Popis | Uzly | Řezy | Markdown |",
            "| ---: | --- | --- | ---: | ---: | --- |",
        ]
    )
    for chapter_number, chapter in enumerate(chapters, 1):
        cut_count = sum(len(node.cuts) for node in chapter.nodes)
        lines.append(
            f"| {chapter_number} | {_markdown_cell(chapter.title)} | "
            f"{_markdown_cell(chapter.description)} | {len(chapter.nodes)} | "
            f"{cut_count} | [{_markdown_cell(chapter.title)}]("
            f"{CHAPTER_DIRECTORY_NAME}/{chapter.chapter_id}.md) |"
        )
    lines.append("")
    return "\n".join(lines)


ENGLISH_CHAPTER_TITLES = {
    "platformni-zaklady": "Platform foundations",
    "jadro-runtime": "Runtime core",
    "personal-1-0-0": "Personal 1.0.0",
    "volitelne-trate": "Optional tracks",
    "teams": "Teams",
    "enterprise": "Enterprise",
    "prurezove-capability-trate": "Cross-cutting capability tracks",
}


def _chapter_table(chapters: list[RoadmapChapter], *, language: str) -> str:
    if language == "cs":
        header = (
            "| # | Kapitola | Uzly | Řezy | Markdown kapitoly |\n"
            "| ---: | --- | ---: | ---: | --- |"
        )
        rows = [header]
        for chapter_number, chapter in enumerate(chapters, 1):
            cut_count = sum(len(node.cuts) for node in chapter.nodes)
            rows.append(
                f"| {chapter_number} | {_markdown_cell(chapter.title)} | "
                f"{len(chapter.nodes)} | {cut_count} | "
                f"[Otevřít kapitolu](roadmap-chapters/{chapter.chapter_id}.md) |"
            )
        return "\n".join(rows)

    header = (
        "| # | Chapter | Nodes | Cuts | Chapter Markdown |\n"
        "| ---: | --- | ---: | ---: | --- |"
    )
    rows = [header]
    for chapter_number, chapter in enumerate(chapters, 1):
        cut_count = sum(len(node.cuts) for node in chapter.nodes)
        title = ENGLISH_CHAPTER_TITLES.get(chapter.chapter_id, chapter.title)
        rows.append(
            f"| {chapter_number} | {_markdown_cell(title)} | {len(chapter.nodes)} | "
            f"{cut_count} | [Open chapter](roadmap-chapters/{chapter.chapter_id}.md) |"
        )
    return "\n".join(rows)


def _replace_marked_block(text: str, block: str) -> str:
    start = text.find(CHAPTER_TABLE_START)
    end = text.find(CHAPTER_TABLE_END)
    if start < 0 or end < 0 or end < start:
        raise ValueError("roadmap graph index is missing chapter table markers")
    end += len(CHAPTER_TABLE_END)
    replacement = f"{CHAPTER_TABLE_START}\n\n{block.strip()}\n\n{CHAPTER_TABLE_END}"
    return text[:start] + replacement + text[end:]


def _stale_generated_files(
    output_dir: Path,
    expected_names: set[str],
) -> list[Path]:
    stale: list[Path] = []
    for directory_name, pattern in (
        (CHAPTER_DIRECTORY_NAME, "*.md"),
        (NODE_GRAPH_DIRECTORY_NAME, "*.svg"),
    ):
        directory = output_dir / directory_name
        if not directory.exists():
            continue
        for path in directory.rglob(pattern):
            relative = path.relative_to(output_dir).as_posix()
            if relative not in expected_names:
                stale.append(path)
    return stale


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="apps/jarvis/visuals/roadmap-editions.svg")
    parser.add_argument("--output-dir", default="apps/jarvis/visuals")
    parser.add_argument("--page-height", type=int, default=DEFAULT_PAGE_HEIGHT)
    parser.add_argument("--overlap", type=int, default=DEFAULT_OVERLAP)
    parser.add_argument("--content-y-scale", type=float, default=DEFAULT_CONTENT_Y_SCALE)
    parser.add_argument("--check", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    source = Path(args.input).resolve()
    output_dir = Path(args.output_dir).resolve()
    expected = split_svg(
        source,
        page_height=args.page_height,
        overlap=args.overlap,
        content_y_scale=args.content_y_scale,
    )
    preview_expected = [
        (
            f"{PREVIEW_DIRECTORY_NAME}/{Path(svg_name).stem}.md",
            _preview_text(svg_name, index + 1, len(expected)),
        )
        for index, (svg_name, _) in enumerate(expected)
    ]
    chapters, legend = extract_chapters(source, page_height=args.page_height)
    node_graph_expected = split_node_graphs(source, chapters)
    chapter_expected = [
        (
            f"{CHAPTER_DIRECTORY_NAME}/{chapter.chapter_id}.md",
            _chapter_markdown(
                chapter,
                chapter_number=index + 1,
                chapter_total=len(chapters),
                legend=legend,
            ),
        )
        for index, chapter in enumerate(chapters)
    ]
    chapter_index = [(CHAPTER_INDEX_NAME, _chapter_index_text(chapters, legend))]
    docs_expected = []
    for filename, language in (
        ("roadmap-graphs.cs.md", "cs"),
        ("roadmap-graphs.md", "en"),
    ):
        document_path = output_dir / filename
        document = document_path.read_text(encoding="utf-8")
        docs_expected.append(
            (
                filename,
                _replace_marked_block(document, _chapter_table(chapters, language=language)),
            )
        )
    all_expected = [
        *expected,
        *preview_expected,
        *node_graph_expected,
        *chapter_expected,
        *chapter_index,
        *docs_expected,
    ]
    expected_names = {name for name, _ in all_expected}
    stale = _stale_generated_files(output_dir, expected_names)
    mismatches = [
        name for name, text in all_expected
        if not (output_dir / name).exists() or (output_dir / name).read_text(encoding="utf-8") != text
    ]
    mismatches.extend(path.relative_to(output_dir).as_posix() for path in stale)
    if args.check:
        return 1 if mismatches else 0
    output_dir.mkdir(parents=True, exist_ok=True)
    for name, text in all_expected:
        output_path = output_dir / name
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(text, encoding="utf-8")
    for path in stale:
        path.unlink()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
