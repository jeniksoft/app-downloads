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
from pathlib import Path
from typing import Iterable


SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)
TRANSLATE_RE = re.compile(r"translate\(\s*[-+0-9.eE]+(?:\s*[, ]\s*)([-+0-9.eE]+)")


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


def _make_text(text: str, *, x: float, y: float, class_name: str = "title") -> ET.Element:
    element = ET.Element(
        f"{{{SVG_NS}}}text",
        {"class": class_name, "x": f"{x:.1f}", "y": f"{y:.1f}"},
    )
    element.text = text
    return element


def split_svg(source: Path, *, page_height: int = 8000, overlap: int = 120) -> list[tuple[str, str]]:
    if page_height <= 0:
        raise ValueError("page_height must be positive")
    if overlap < 0 or overlap >= page_height:
        raise ValueError("overlap must be >= 0 and smaller than page_height")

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

    outputs: list[tuple[str, str]] = []
    for page_index in range(pages):
        start = max(0.0, page_index * page_height - (overlap if page_index else 0))
        end = min(total_height, (page_index + 1) * page_height + (overlap if page_index + 1 < pages else 0))
        content_height = end - start
        margin = 72.0
        page_total_height = content_height + margin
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
            "transform": f"translate(0 {margin - start:.1f})",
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


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="apps/jarvis/visuals/roadmap-editions.svg")
    parser.add_argument("--output-dir", default="apps/jarvis/visuals")
    parser.add_argument("--page-height", type=int, default=8000)
    parser.add_argument("--overlap", type=int, default=120)
    parser.add_argument("--check", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    source = Path(args.input).resolve()
    output_dir = Path(args.output_dir).resolve()
    expected = split_svg(source, page_height=args.page_height, overlap=args.overlap)
    mismatches = [
        name for name, text in expected
        if not (output_dir / name).exists() or (output_dir / name).read_text(encoding="utf-8") != text
    ]
    if args.check:
        return 1 if mismatches else 0
    output_dir.mkdir(parents=True, exist_ok=True)
    for name, text in expected:
        (output_dir / name).write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
