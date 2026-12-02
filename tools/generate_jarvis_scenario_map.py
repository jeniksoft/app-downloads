#!/usr/bin/env python3
"""Generate the public Jarvis single-computer scenario map.

The input is the sanitised scenario inventory emitted by CPM's deterministic
scenario runtime.  Only scenario IDs, statuses, block summaries and the source
revision are copied to the public projection; prompts, evidence paths,
workspace paths, model output and host identifiers never leave the private
checkout.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Any


STATUS_ORDER = ("PASS", "NOT_RUN", "FAIL", "UNKNOWN", "DIRTY")
STATUS_COLORS = {
    "PASS": "#35f2b4",
    "NOT_RUN": "#6ca8ff",
    "FAIL": "#ff5f8f",
    "UNKNOWN": "#c792ea",
    "DIRTY": "#ffc857",
}
STATUS_LABELS_CS = {
    "PASS": "HOTOVO / PASS",
    "NOT_RUN": "NEPROBĚHNUTO",
    "FAIL": "SELHÁNÍ",
    "UNKNOWN": "NEZNÁMÉ",
    "DIRTY": "OVLIVNĚNO ZMĚNOU",
}
STATUS_LABELS_EN = {
    "PASS": "PASS",
    "NOT_RUN": "NOT RUN",
    "FAIL": "FAIL",
    "UNKNOWN": "UNKNOWN",
    "DIRTY": "IMPACTED",
}
SCENARIO_ID_RE = re.compile(r"^F(\d+)$", re.IGNORECASE)


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def numeric_id(value: str) -> int:
    match = SCENARIO_ID_RE.fullmatch(value.strip())
    if not match:
        raise ValueError(f"Invalid scenario ID: {value!r}")
    return int(match.group(1))


def normalize_status(value: Any) -> str:
    status = str(value or "UNKNOWN").upper()
    return status if status in STATUS_ORDER else "UNKNOWN"


def block_id(number: int, width: int) -> str:
    start = (number // 10) * 10
    end = start + 9
    return f"F{start:0{width}d}-F{end:0{width}d}"


def build_snapshot(inventory: dict[str, Any]) -> dict[str, Any]:
    raw_scenarios = inventory.get("scenarios")
    if not isinstance(raw_scenarios, list) or not raw_scenarios:
        raise ValueError("Inventory must contain a non-empty scenarios list")

    scenarios: list[dict[str, Any]] = []
    seen: set[str] = set()
    for raw in raw_scenarios:
        if not isinstance(raw, dict):
            raise ValueError("Every inventory scenario must be an object")
        scenario_id = str(raw.get("id", "")).upper()
        number = numeric_id(scenario_id)
        if scenario_id in seen:
            raise ValueError(f"Duplicate scenario ID: {scenario_id}")
        seen.add(scenario_id)
        scenarios.append({
            "id": scenario_id,
            "number": number,
            "status": normalize_status(raw.get("status")),
        })

    scenarios.sort(key=lambda item: item["number"])
    width = max(2, max(len(str(item["number"])) for item in scenarios))
    for item in scenarios:
        item["block"] = block_id(item["number"], width if item["number"] >= 100 else 2)

    counts = Counter(item["status"] for item in scenarios)
    by_block: dict[str, list[dict[str, Any]]] = {}
    for item in scenarios:
        by_block.setdefault(item["block"], []).append(item)
    blocks = []
    for block, members in by_block.items():
        block_counts = Counter(item["status"] for item in members)
        blocks.append({
            "id": block,
            "total": len(members),
            "passed": block_counts.get("PASS", 0),
            "status_counts": {status: block_counts.get(status, 0) for status in STATUS_ORDER},
            "scenarios": [{"id": item["id"], "status": item["status"]} for item in members],
        })

    next_scenario = next((item["id"] for item in scenarios if item["status"] != "PASS"), None)
    snapshot = {
        "schema": "maunder.jarvis.single-computer-scenario-status.v1",
        "source_revision": str(inventory.get("source_revision", "unknown")),
        "live_inventory_used": True,
        "total_scenarios": len(scenarios),
        "next_scenario": next_scenario,
        "status_counts": {status: counts.get(status, 0) for status in STATUS_ORDER},
        "passed_scenarios": [item["id"] for item in scenarios if item["status"] == "PASS"],
        "blocks": blocks,
        "scenarios": [{"id": item["id"], "status": item["status"], "block": item["block"]} for item in scenarios],
        "public_projection": {
            "includes": ["scenario ID", "status", "block"],
            "excludes": ["prompt", "evidence paths", "workspace paths", "model output", "host identifiers"],
        },
    }
    # Preserve the deterministic runtime's freshness attestation when the
    # public map is regenerated from its sanitized projection.  Older/manual
    # inventories intentionally remain buildable for tooling tests, but the
    # report generator rejects their resulting status until a fresh runtime
    # export supplies this attestation.
    for key in ("runtime_schema", "generated_utc", "freshness"):
        value = inventory.get(key)
        if value is not None:
            snapshot[key] = value
    return snapshot


def esc(value: Any) -> str:
    return html.escape(str(value), quote=True)


def render_svg(snapshot: dict[str, Any], english: bool = False) -> str:
    blocks = snapshot["blocks"]
    columns = 8
    card_width = 188
    card_height = 112
    gap_x = 16
    gap_y = 16
    margin_x = 44
    top = 188
    rows = (len(blocks) + columns - 1) // columns
    width = margin_x * 2 + columns * card_width + (columns - 1) * gap_x
    height = top + rows * card_height + (rows - 1) * gap_y + 126
    counts = snapshot["status_counts"]
    title = "Jarvis single-computer scenario map" if english else "Jarvis mapa single-computer scénářů"
    heading = "SCENARIO STATUS MAP" if english else "MAPA STAVŮ SCÉNÁŘŮ"
    description = (
        "Sanitised status map for all deterministic single-computer scenarios."
        if english
        else "Sanitizovaná mapa stavů všech deterministických single-computer scénářů."
    )
    total_label = "SCENARIOS" if english else "SCÉNÁŘŮ"
    next_label = "NEXT" if english else "DALŠÍ"
    svg: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc" viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
        f'<title id="title">{esc(title)}</title>',
        f'<desc id="desc">{esc(description)}</desc>',
        """<defs>
          <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#050b1e"/><stop offset="0.55" stop-color="#101a38"/><stop offset="1" stop-color="#070b18"/></linearGradient>
          <linearGradient id="panel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#172955" stop-opacity=".96"/><stop offset="1" stop-color="#0b1430" stop-opacity=".98"/></linearGradient>
          <filter id="glow"><feGaussianBlur stdDeviation="3" result="blur"/><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
          <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#7da4e8" stroke-opacity=".08"/></pattern>
        </defs>""",
        f'<rect width="{width}" height="{height}" fill="url(#bg)"/>',
        f'<rect x="18" y="18" width="{width - 36}" height="{height - 36}" rx="22" fill="url(#grid)" stroke="#31568f" stroke-opacity=".7"/>',
        f'<text x="{margin_x}" y="70" fill="#8fbaff" font-family="Segoe UI,Arial,sans-serif" font-size="16" letter-spacing="4">MAUNDER / JARVIS</text>',
        f'<text x="{margin_x}" y="112" fill="#f4f8ff" font-family="Segoe UI,Arial,sans-serif" font-size="32" font-weight="700" letter-spacing="1.4">{esc(heading)}</text>',
        f'<text x="{margin_x}" y="144" fill="#93a9ce" font-family="Segoe UI,Arial,sans-serif" font-size="14">LIVE SCENARIO INVENTORY · {esc(snapshot["source_revision"][:16])}</text>',
        f'<text x="{width - margin_x}" y="68" text-anchor="end" fill="#d9e7ff" font-family="Segoe UI,Arial,sans-serif" font-size="17">{snapshot["total_scenarios"]} {total_label}</text>',
        f'<text x="{width - margin_x}" y="96" text-anchor="end" fill="{STATUS_COLORS["PASS"]}" font-family="Segoe UI,Arial,sans-serif" font-size="17">{counts["PASS"]} {STATUS_LABELS_EN["PASS"] if english else "HOTOVO"}</text>',
        f'<text x="{width - margin_x}" y="122" text-anchor="end" fill="#a9c8ff" font-family="Segoe UI,Arial,sans-serif" font-size="15">{next_label}: {esc(snapshot["next_scenario"] or "—")}</text>',
        f'<line x1="{margin_x}" y1="164" x2="{width - margin_x}" y2="164" stroke="#4676bd" stroke-opacity=".5"/>',
    ]

    for index, block in enumerate(blocks):
        col = index % columns
        row = index // columns
        x = margin_x + col * (card_width + gap_x)
        y = top + row * (card_height + gap_y)
        passed = block["passed"]
        card_color = STATUS_COLORS["PASS"] if passed == block["total"] else "#31568f"
        svg.append(f'<g id="block-{esc(block["id"])}">')
        svg.append(f'<rect x="{x}" y="{y}" width="{card_width}" height="{card_height}" rx="12" fill="url(#panel)" stroke="{card_color}" stroke-opacity=".8"/>')
        svg.append(f'<text x="{x + 14}" y="{y + 25}" fill="#f4f8ff" font-family="Segoe UI,Arial,sans-serif" font-size="15" font-weight="700">{esc(block["id"])}</text>')
        svg.append(f'<text x="{x + card_width - 14}" y="{y + 25}" text-anchor="end" fill="{card_color}" font-family="Consolas,monospace" font-size="13">{passed}/{block["total"]}</text>')
        for cell_index, scenario in enumerate(block["scenarios"]):
            cell_col = cell_index % 5
            cell_row = cell_index // 5
            cell_x = x + 14 + cell_col * 31
            cell_y = y + 39 + cell_row * 29
            status = scenario["status"]
            color = STATUS_COLORS[status]
            number = scenario["id"][1:]
            svg.append(f'<g><title>{esc(scenario["id"])} — {esc(STATUS_LABELS_EN[status] if english else STATUS_LABELS_CS[status])}</title>')
            svg.append(f'<rect x="{cell_x}" y="{cell_y}" width="24" height="20" rx="5" fill="{color}" fill-opacity=".17" stroke="{color}" stroke-opacity=".82"/>')
            svg.append(f'<text x="{cell_x + 12}" y="{cell_y + 14}" text-anchor="middle" fill="{color}" font-family="Consolas,monospace" font-size="10" font-weight="700">{esc(number)}</text></g>')
        svg.append('</g>')

    legend_y = height - 78
    legend_x = margin_x
    for index, status in enumerate(STATUS_ORDER):
        x = legend_x + index * 210
        label = STATUS_LABELS_EN[status] if english else STATUS_LABELS_CS[status]
        svg.append(f'<circle cx="{x + 6}" cy="{legend_y}" r="6" fill="{STATUS_COLORS[status]}" filter="url(#glow)"/>')
        svg.append(f'<text x="{x + 20}" y="{legend_y + 5}" fill="#cfe0ff" font-family="Segoe UI,Arial,sans-serif" font-size="12">{esc(label)} · {counts[status]}</text>')
    svg.append('</svg>')
    return "\n".join(svg) + "\n"


def scenario_readme_section(snapshot: dict[str, Any], english: bool = False) -> str:
    counts = snapshot["status_counts"]
    passed = ", ".join(snapshot["passed_scenarios"]) if snapshot["passed_scenarios"] else "—"
    if english:
        return f"""<!-- JARVIS_SCENARIO_MAP_BEGIN -->
## Single-computer QA scenario map

![Jarvis single-computer scenario status map](visuals/scenario-map.en.svg)

This map is the public, sanitised projection of the deterministic scenario
runtime. It covers **{snapshot['total_scenarios']} scenarios**: **{counts['PASS']} PASS**,
{counts['NOT_RUN']} not run, {counts['FAIL']} failed, {counts['UNKNOWN']} unknown and
{counts['DIRTY']} impacted by a dependency change. The next scheduler item is
**{snapshot['next_scenario'] or 'none'}**. A PASS is counted only after route,
result, durable receipt, target-effect/read-back and semantic verification.

Completed scenario IDs in this snapshot: `{passed}`.

The machine-readable snapshot is [`scenario-status.json`](scenario-status.json),
and the regularly refreshed evidence table is [`scenario-report.md`](scenario-report.md).
It contains only scenario IDs, statuses and ten-scenario blocks; prompts,
evidence paths, workspace paths, model output and host identifiers are excluded.
Source revision: `{snapshot['source_revision']}`. Export the snapshot from the
canonical scenario runtime's `public` command before regenerating this map and
report; legacy snapshots without the runtime freshness attestation are
rejected. This is QA progress, not a release-readiness claim.
<!-- JARVIS_SCENARIO_MAP_END -->"""
    return f"""<!-- JARVIS_SCENARIO_MAP_BEGIN -->
## QA mapa single-computer scénářů

![Jarvis mapa stavů single-computer scénářů](visuals/scenario-map.svg)

Mapa je veřejná sanitizovaná projekce deterministického scénářového runtime.
Pokrývá **{snapshot['total_scenarios']} scénářů**: **{counts['PASS']} PASS**,
{counts['NOT_RUN']} neproběhnuto, {counts['FAIL']} selhání, {counts['UNKNOWN']}
neznámých a {counts['DIRTY']} ovlivněných změnou závislostí. Další položkou
scheduleru je **{snapshot['next_scenario'] or 'žádná'}**. PASS se započítá až po
ověření route, result, durable receipt, skutečného účinku/read-backu a
sémantické kontroly.

Hotové ID scénářů v tomto snímku: `{passed}`.

Strojově čitelný snímek je [`scenario-status.json`](scenario-status.json) a
pravidelně obnovovaná tabulka důkazů je [`scenario-report.cs.md`](scenario-report.cs.md).
Obsahuje pouze ID scénářů, jejich stav a bloky po deseti; zadání, cesty k
důkazům, pracovní cesty, výstup modelu ani identita hosta se nezveřejňují.
Zdrojová revize: `{snapshot['source_revision']}`. Snímek nejdřív exportuj
příkazem `public` kanonického scénářového runtime a teprve potom obnov mapu a
report; staré snímky bez runtime otisku čerstvosti se odmítnou. Jde o QA
postup, nikoli o prohlášení připravenosti k vydání.
<!-- JARVIS_SCENARIO_MAP_END -->"""


def roadmap_graphs_section(english: bool = False) -> str:
    if english:
        return """<!-- JARVIS_ROADMAP_GRAPHS_BEGIN -->
## Roadmap graphs

The roadmap visuals are part of this repository. The compact graphs are shown
below; the detailed graph index is a separate Markdown page so GitHub can
render the roadmap in bounded pages instead of trying to display one 60,000px
SVG.

![Jarvis roadmap implementation overview](visuals/implementation-overview.svg)

![Jarvis architecture dependency graph](visuals/architecture-map.svg)

![Jarvis architecture chapters](visuals/architecture-chapters.svg)

![Jarvis progress history](visuals/progress-history.svg)

[Detailed roadmap graph index](visuals/roadmap-graphs.md) ·
[Czech graph index](visuals/roadmap-graphs.cs.md).
The roadmap metrics are separate from the single-computer QA PASS count above.
<!-- JARVIS_ROADMAP_GRAPHS_END -->"""
    return """<!-- JARVIS_ROADMAP_GRAPHS_BEGIN -->
## Grafy roadmapy

Roadmapové vizualizace jsou součástí tohoto repozitáře. Kompaktní grafy jsou
zobrazené níže; podrobné grafy mají samostatnou Markdown stránku, aby je GitHub
vykreslil po omezených stránkách místo jednoho SVG vysokého přes 60 000 px.

![Přehled implementace roadmapy Jarvis](visuals/implementation-overview.svg)

![Graf architektonických závislostí Jarvis](visuals/architecture-map.svg)

![Architektonické kapitoly Jarvis](visuals/architecture-chapters.svg)

![Historie pokroku Jarvis](visuals/progress-history.svg)

[Podrobný index grafů roadmapy](visuals/roadmap-graphs.cs.md) ·
[anglický index grafů](visuals/roadmap-graphs.md).
Metriky roadmapy jsou oddělené od počtu PASS single-computer scénářů výše.
<!-- JARVIS_ROADMAP_GRAPHS_END -->"""


def replace_or_insert(path: Path, section: str, marker: str, before_heading: str) -> None:
    original = path.read_text(encoding="utf-8") if path.exists() else ""
    pattern = re.compile(rf"<!-- {re.escape(marker)}_BEGIN -->.*?<!-- {re.escape(marker)}_END -->", re.S)
    if pattern.search(original):
        updated = pattern.sub(lambda _match: section, original)
    elif before_heading in original:
        updated = original.replace(before_heading, section + "\n\n" + before_heading, 1)
    else:
        updated = original.rstrip() + "\n\n" + section + "\n"
    path.write_text(updated.rstrip() + "\n", encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", required=True)
    parser.add_argument("--output-root", default=".")
    parser.add_argument("--check", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = Path(args.output_root).resolve()
    snapshot = build_snapshot(read_json(Path(args.inventory).resolve()))
    status_path = root / "apps/jarvis/scenario-status.json"
    svg_path = root / "apps/jarvis/visuals/scenario-map.svg"
    svg_en_path = root / "apps/jarvis/visuals/scenario-map.en.svg"
    readme_cs = root / "apps/jarvis/README.cs.md"
    readme_en = root / "apps/jarvis/README.md"
    status_text = json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n"
    svg_text = render_svg(snapshot, english=False)
    svg_en_text = render_svg(snapshot, english=True)
    if args.check:
        pattern = re.compile(r"<!-- JARVIS_SCENARIO_MAP_BEGIN -->.*?<!-- JARVIS_SCENARIO_MAP_END -->", re.S)
        current_cs = readme_cs.read_text(encoding="utf-8")
        current_en = readme_en.read_text(encoding="utf-8")
        expected_cs = pattern.sub(lambda _match: scenario_readme_section(snapshot, False), current_cs)
        expected_en = pattern.sub(lambda _match: scenario_readme_section(snapshot, True), current_en)
        graph_pattern = re.compile(r"<!-- JARVIS_ROADMAP_GRAPHS_BEGIN -->.*?<!-- JARVIS_ROADMAP_GRAPHS_END -->", re.S)
        expected_cs = graph_pattern.sub(lambda _match: roadmap_graphs_section(False), expected_cs)
        expected_en = graph_pattern.sub(lambda _match: roadmap_graphs_section(True), expected_en)
        return 0 if (
            status_path.read_text(encoding="utf-8") == status_text
            and svg_path.read_text(encoding="utf-8") == svg_text
            and svg_en_path.read_text(encoding="utf-8") == svg_en_text
            and expected_cs == readme_cs.read_text(encoding="utf-8")
            and expected_en == readme_en.read_text(encoding="utf-8")
            and graph_pattern.search(current_cs)
            and graph_pattern.search(current_en)
        ) else 1
    status_path.write_text(status_text, encoding="utf-8")
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(svg_text, encoding="utf-8")
    svg_en_path.write_text(svg_en_text, encoding="utf-8")
    replace_or_insert(readme_cs, scenario_readme_section(snapshot, False), "JARVIS_SCENARIO_MAP", "## Co se připravuje")
    replace_or_insert(readme_en, scenario_readme_section(snapshot, True), "JARVIS_SCENARIO_MAP", "## What is being prepared")
    replace_or_insert(readme_cs, roadmap_graphs_section(False), "JARVIS_ROADMAP_GRAPHS", "## Co se připravuje")
    replace_or_insert(readme_en, roadmap_graphs_section(True), "JARVIS_ROADMAP_GRAPHS", "## What is being prepared")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
