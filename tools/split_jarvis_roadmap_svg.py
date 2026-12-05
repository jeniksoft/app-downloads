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
class RoadmapNode:
    node_id: str
    description: str
    status: str
    source: str
    source_y: float


@dataclass(frozen=True)
class RoadmapChapter:
    chapter_id: str
    title: str
    area: str
    description: str
    summary: str
    status: str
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


def _chapter_section_end(children: list[ET.Element], start: int) -> int:
    for index in range(start + 1, len(children)):
        element = children[index]
        if _tag(element) == "rect" and element.get("data-source-chapter-id"):
            return index
    return len(children)


def _node_from_section(
    children: list[ET.Element],
    start: int,
    end: int,
) -> RoadmapNode:
    row = children[start]
    row_end = end
    for index in range(start + 1, end):
        element = children[index]
        if _tag(element) == "rect" and "roadmap-item-row" in _class_tokens(element):
            row_end = index
            break

    node_id = ""
    description_parts: list[str] = []
    status = ""
    aria_label = ""
    for element in children[start + 1:row_end]:
        if _tag(element) == "text":
            value = _element_text(element)
            x = element.get("x")
            classes = _class_tokens(element)
            if "label" in classes and not node_id:
                node_id = value
            elif "small" in classes and x == "168.0":
                description_parts.append(value)
            elif "small" in classes and x == "1420.0" and not status:
                status = value
        elif _tag(element) == "g" and not aria_label:
            aria_label = element.get("aria-label", "").strip()

    if not status and aria_label:
        status = _status_from_aria(aria_label)
    source = _strip_prefix(_child_title(row), "Technický podklad řezu:")
    return RoadmapNode(
        node_id=node_id,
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
    """Extract chapter and node text from the canonical roadmap SVG."""

    if page_height <= 0:
        raise ValueError("page_height must be positive")
    root = ET.parse(source).getroot()
    children = list(root)
    chapters: list[RoadmapChapter] = []
    area = ""
    area_header_pending = False
    for index, element in enumerate(children):
        element_classes = _class_tokens(element)
        if _tag(element) == "rect" and "roadmap-group-header" in element_classes:
            area_header_pending = True
            continue
        if area_header_pending and _tag(element) == "text" and "label" in element_classes:
            area = _element_text(element)
            area_header_pending = False
        if _tag(element) != "rect" or not element.get("data-source-chapter-id"):
            continue

        chapter_id = element.get("data-source-chapter-id", "")
        section_end = _chapter_section_end(children, index)
        section = children[index + 1:section_end]
        chapter_description = ""
        summary_parts: list[str] = []
        nodes: list[RoadmapNode] = []
        chapter_header_done = False
        for offset, child in enumerate(section, index + 1):
            if _tag(child) == "rect" and "roadmap-item-row" in _class_tokens(child):
                chapter_header_done = True
                nodes.append(_node_from_section(children, offset, section_end))
                continue
            if chapter_header_done:
                continue
            if _tag(child) == "text" and child.get("class") == "small":
                value = _element_text(child)
                if child.get("x") == "80.0" and not chapter_description:
                    chapter_description = re.sub(
                        rf"^Uzel\s+{re.escape(chapter_id)}\s*[—–·:-]\s*",
                        "",
                        value,
                    )
                elif child.get("x") == "1420.0":
                    summary_parts.append(value)

        summary = " ".join(summary_parts)
        status = summary.rsplit("·", 1)[-1].strip() if summary else ""
        title = _strip_prefix(_child_title(element), "Zdrojový název kapitoly:")
        title = re.sub(
            rf"^{re.escape(chapter_id)}\s*[—–·:-]\s*",
            "",
            title,
        )
        source_y = _number(element.get("y"))
        chapters.append(
            RoadmapChapter(
                chapter_id=chapter_id,
                title=title,
                area=area,
                description=chapter_description,
                summary=summary,
                status=status,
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


def _preview_text(svg_name: str, page_number: int, page_count: int) -> str:
    """Return a GitHub Markdown wrapper that renders one SVG at full width."""

    return (
        f"# Jarvis roadmap — page {page_number:02d} of {page_count}\n\n"
        "[Back to the roadmap graph index](../roadmap-graphs.md) · "
        f"[Open the source SVG](../{svg_name})\n\n"
        f"![Jarvis roadmap page {page_number:02d} — full-width preview](../{svg_name})\n"
    )


def _chapter_markdown(
    chapter: RoadmapChapter,
    *,
    chapter_number: int,
    chapter_total: int,
    legend: tuple[tuple[str, str, str], ...],
) -> str:
    """Render one chapter as readable, accessible Markdown."""

    source_svg = f"roadmap-editions-{chapter.source_page:02d}.svg"
    source_preview = f"roadmap-pages/roadmap-editions-{chapter.source_page:02d}.md"
    lines = [
        f"# {chapter.chapter_id} — {chapter.title}",
        "",
        f"- **Oblast:** {_markdown_cell(chapter.area)}",
        f"- **Popis uzlu:** {_markdown_cell(chapter.description)}",
        f"- **Stav kapitoly:** {_markdown_cell(chapter.status)}",
        f"- **Souhrn:** {_markdown_cell(chapter.summary)}",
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
            f"Počet uzlů v kapitole {chapter.chapter_id}: {len(chapter.nodes)}. "
            f"Je to kapitola {chapter_number} z {chapter_total}.",
            "",
            "| Uzel | Popis | Stav | Technický podklad |",
            "| --- | --- | --- | --- |",
        ]
    )
    if chapter.nodes:
        lines.extend(
            f"| {_markdown_cell(node.node_id)} | {_markdown_cell(node.description)} | "
            f"{_markdown_cell(node.status)} | {_markdown_cell(node.source)} |"
            for node in chapter.nodes
        )
    else:
        lines.append("| — | Kapitola zatím nemá rozepsané uzly. | — | — |")
    lines.append("")
    return "\n".join(lines)


def _chapter_index_text(
    chapters: list[RoadmapChapter],
    legend: tuple[tuple[str, str, str], ...],
) -> str:
    lines = [
        "# Kapitoly roadmapy Jarvise",
        "",
        "Tento index rozděluje kanonickou roadmapu podle uzlů kapitoly. Každá "
        "kapitola má vlastní Markdown s legendou, popisem a rozepsanými uzly; "
        "grafický SVG náhled zůstává dostupný jako zdroj.",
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
            "| Oblast | Kapitola | Popis | Stav | Uzly | Markdown |",
            "| --- | --- | --- | --- | ---: | --- |",
        ]
    )
    for chapter in chapters:
        lines.append(
            f"| {_markdown_cell(chapter.area)} | "
            f"{_markdown_cell(chapter.chapter_id)} — {_markdown_cell(chapter.title)} | "
            f"{_markdown_cell(chapter.description)} | {_markdown_cell(chapter.status)} | "
            f"{len(chapter.nodes)} | [{_markdown_cell(chapter.chapter_id)}]("
            f"{CHAPTER_DIRECTORY_NAME}/{chapter.chapter_id}.md) |"
        )
    lines.append("")
    return "\n".join(lines)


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
    all_expected = [*expected, *preview_expected, *chapter_expected, *chapter_index]
    mismatches = [
        name for name, text in all_expected
        if not (output_dir / name).exists() or (output_dir / name).read_text(encoding="utf-8") != text
    ]
    if args.check:
        return 1 if mismatches else 0
    output_dir.mkdir(parents=True, exist_ok=True)
    for name, text in all_expected:
        output_path = output_dir / name
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
