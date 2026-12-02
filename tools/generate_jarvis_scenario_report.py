#!/usr/bin/env python3
"""Generate the bilingual public single-computer scenario evidence report."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


STATUS_ORDER = ("PASS", "NOT_RUN", "FAIL", "UNKNOWN", "DIRTY")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")


def read_status(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema") != "maunder.jarvis.single-computer-scenario-status.v1":
        raise ValueError("unsupported scenario-status schema")
    counts = data.get("status_counts")
    if not isinstance(counts, dict) or any(status not in counts for status in STATUS_ORDER):
        raise ValueError("scenario-status is missing status counts")
    if not isinstance(data.get("blocks"), list):
        raise ValueError("scenario-status is missing blocks")
    freshness = data.get("freshness")
    if not isinstance(freshness, dict):
        raise ValueError("scenario-status is missing runtime freshness attestation")
    if freshness.get("schema") != "jarvis.scenario-public-freshness.v1":
        raise ValueError("scenario-status has unsupported freshness schema")
    if freshness.get("attested_by_runtime") is not True:
        raise ValueError("scenario-status is not attested by the deterministic runtime")
    if freshness.get("canonical_ledger") is not True:
        raise ValueError("scenario-status was not exported from the canonical evidence ledger")
    source_revision = str(data.get("source_revision", ""))
    if freshness.get("catalog_source_revision") != source_revision or not source_revision:
        raise ValueError("scenario-status catalog fingerprint is not bound to the snapshot")
    ledger_digest = str(freshness.get("evidence_ledger_sha256", ""))
    if not HEX64_RE.fullmatch(ledger_digest):
        raise ValueError("scenario-status is missing the evidence-ledger SHA-256")
    if not isinstance(data.get("generated_utc"), str) or not data["generated_utc"].strip():
        raise ValueError("scenario-status is missing generated_utc")
    total = int(data.get("total_scenarios", -1))
    if total < 0 or sum(int(counts[status]) for status in STATUS_ORDER) != total:
        raise ValueError("scenario-status counts do not add up to total_scenarios")
    scenarios = data.get("scenarios")
    if not isinstance(scenarios, list) or len(scenarios) != total:
        raise ValueError("scenario-status scenario projection does not match total_scenarios")
    scenario_ids = [str(item.get("id", "")) for item in scenarios if isinstance(item, dict)]
    if len(scenario_ids) != total or len(set(scenario_ids)) != total:
        raise ValueError("scenario-status contains duplicate or malformed scenario IDs")
    expected_passed = [item_id for item_id, item in zip(scenario_ids, scenarios) if item.get("status") == "PASS"]
    if data.get("passed_scenarios") != expected_passed:
        raise ValueError("scenario-status passed_scenarios is not bound to the scenario projection")
    block_total = 0
    for block in data["blocks"]:
        if not isinstance(block, dict) or not isinstance(block.get("status_counts"), dict):
            raise ValueError("scenario-status contains a malformed block")
        block_counts = block["status_counts"]
        if any(status not in block_counts for status in STATUS_ORDER):
            raise ValueError("scenario-status block is missing status counts")
        if sum(int(block_counts[status]) for status in STATUS_ORDER) != int(block.get("total", -1)):
            raise ValueError("scenario-status block counts do not add up")
        if int(block.get("passed", -1)) != int(block_counts["PASS"]):
            raise ValueError("scenario-status block passed count is not bound to its counts")
        block_total += int(block["total"])
    if block_total != total:
        raise ValueError("scenario-status block totals do not match total_scenarios")
    return data


def block_status(block: dict[str, Any]) -> str:
    counts = block.get("status_counts", {})
    if counts.get("DIRTY", 0):
        return "DIRTY"
    if counts.get("FAIL", 0):
        return "FAIL"
    if counts.get("UNKNOWN", 0):
        return "UNKNOWN"
    if counts.get("PASS", 0) == block.get("total", 0):
        return "PASS"
    return "NOT_RUN"


def _status_label(status: str, english: bool) -> str:
    labels = {
        "PASS": "PASS" if english else "PASS",
        "NOT_RUN": "NOT RUN" if english else "NEPROBĚHLO",
        "FAIL": "FAIL" if english else "SELHÁNÍ",
        "UNKNOWN": "UNKNOWN" if english else "NEZNÁMÉ",
        "DIRTY": "IMPACTED" if english else "OVLIVNĚNO",
    }
    return labels[status]


def render_report(status: dict[str, Any], *, english: bool, as_of: str) -> str:
    counts = status["status_counts"]
    total = int(status["total_scenarios"])
    passed = int(counts["PASS"])
    not_run = int(counts["NOT_RUN"])
    unknown = int(counts["UNKNOWN"])
    failed = int(counts["FAIL"])
    dirty = int(counts["DIRTY"])
    source_revision = str(status.get("source_revision", "Unknown"))
    next_scenario = str(status.get("next_scenario") or "none")
    freshness = status.get("freshness", {})
    ledger_source_revision = str(freshness.get("ledger_source_revision") or "Unknown")
    ledger_digest = str(freshness.get("evidence_ledger_sha256") or "Unknown")
    source_alignment = (
        "aligned"
        if freshness.get("ledger_source_matches_catalog") is True
        else "catalog extension/change recorded; canonical evidence retained"
    )
    source_alignment_cs = (
        "svázané"
        if freshness.get("ledger_source_matches_catalog") is True
        else "zaznamenané rozšíření/změna katalogu; kanonická evidence zachována"
    )
    if english:
        lines = [
            "# Jarvis single-computer scenario evidence report",
            "",
            f"> Public sanitised snapshot generated on **{as_of}**. This is QA evidence, not a release claim.",
            "",
            "## Current snapshot",
            "",
            "| Metric | Value |",
            "| --- | ---: |",
            f"| Scenarios | {total} |",
            f"| PASS | {passed} |",
            f"| Not run | {not_run} |",
            f"| Failed | {failed} |",
            f"| Unknown | {unknown} |",
            f"| Impacted by dependency change | {dirty} |",
            f"| Next scheduler item | `{next_scenario}` |",
            f"| Source revision fingerprint | `{source_revision}` |",
            f"| Evidence ledger SHA-256 | `{ledger_digest}` |",
            f"| Evidence ledger source revision | `{ledger_source_revision}` |",
            f"| Source/evidence relation | {source_alignment} |",
            "",
            "A scenario is marked PASS only after route, result, durable events or receipt, target effect, read-back and semantic verification. For model-backed scenarios, a cloud-model pass is provisional: the same scenario must also pass through the local-model route before it is considered complete. Local-only execution remains a required compatibility path.",
            "",
            "## Ten-scenario blocks",
            "",
            "| Block | PASS | Not run | Fail | Unknown | Impacted | Block state |",
            "| --- | ---: | ---: | ---: | ---: | ---: | --- |",
        ]
    else:
        lines = [
            "# Evidence scénářů Jarvise na jednom počítači",
            "",
            f"> Veřejný sanitizovaný snímek vytvořený **{as_of}**. Jde o QA evidenci, nikoli o tvrzení připravenosti k vydání.",
            "",
            "## Aktuální snímek",
            "",
            "| Metrika | Hodnota |",
            "| --- | ---: |",
            f"| Scénáře | {total} |",
            f"| PASS | {passed} |",
            f"| Neproběhlo | {not_run} |",
            f"| Selhání | {failed} |",
            f"| Neznámé | {unknown} |",
            f"| Ovlivněné změnou závislostí | {dirty} |",
            f"| Další položka scheduleru | `{next_scenario}` |",
            f"| Otisk zdrojové revize | `{source_revision}` |",
            f"| SHA-256 evidence ledgeru | `{ledger_digest}` |",
            f"| Zdrojová revize evidence ledgeru | `{ledger_source_revision}` |",
            f"| Vztah zdroje a evidence | {source_alignment_cs} |",
            "",
            "Scénář je PASS až po ověření route, result, durable events nebo receipt, skutečného účinku cíle, read-backu a sémantické kontroly. U scénářů s modelem je průchod cloudovým modelem pouze předběžný: stejný scénář musí projít i lokální cestou. Lokální běh zůstává povinnou kompatibilitní cestou.",
            "",
            "## Bloky po deseti scénářích",
            "",
            "| Blok | PASS | Neproběhlo | Selhání | Neznámé | Ovlivněno | Stav bloku |",
            "| --- | ---: | ---: | ---: | ---: | ---: | --- |",
        ]
    for block in status["blocks"]:
        block_counts = block["status_counts"]
        state = block_status(block)
        lines.append(
            f"| `{block['id']}` | {block_counts['PASS']} | {block_counts['NOT_RUN']} | "
            f"{block_counts['FAIL']} | {block_counts['UNKNOWN']} | {block_counts['DIRTY']} | "
            f"{_status_label(state, english)} |"
        )
    if english:
        lines += [
            "",
            "## Re-run rule",
            "",
            "A PASS block is not rerun merely because a new block is being tested. Re-run it only when its code, runtime, model/provider route, host prerequisites, evidence contract or other recorded dependency fingerprint changes. A changed block is marked IMPACTED first and returns to PASS only after fresh evidence.",
            "",
            "## Evidence and update procedure",
            "",
            "The machine-readable source is [`scenario-status.json`](scenario-status.json), and the visual map is [`scenario-map.en.svg`](visuals/scenario-map.en.svg). Refresh this report after each verified block or dependency-impact update with `python tools/generate_jarvis_scenario_report.py --as-of YYYY-MM-DD`, then run its check mode in CI. Prompts, host paths, model output and private evidence locations are intentionally excluded.",
        ]
    else:
        lines += [
            "",
            "## Pravidlo opakování",
            "",
            "PASS blok se neopakuje jen proto, že se testuje nový blok. Opakuj ho pouze při změně jeho kódu, runtime, modelové/providerové cesty, předpokladů hosta, kontraktu důkazů nebo jiného zaznamenaného otisku závislostí. Ovlivněný blok se nejdřív označí jako OVlivněno a na PASS se vrátí až po čerstvém důkazu.",
            "",
            "## Evidence a aktualizace",
            "",
            "Strojový zdroj je [`scenario-status.json`](scenario-status.json) a vizuální mapa [`scenario-map.svg`](visuals/scenario-map.svg). Po každém ověřeném bloku nebo změně závislosti report obnov `python tools/generate_jarvis_scenario_report.py --as-of YYYY-MM-DD` a v CI spusť kontrolní režim. Zadání, cesty hosta, výstup modelu a soukromá místa důkazů se záměrně nezveřejňují.",
        ]
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--status", default="apps/jarvis/scenario-status.json")
    parser.add_argument("--output-root", default=".")
    parser.add_argument("--as-of", default="2026-12-02")
    parser.add_argument("--check", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if not DATE_RE.fullmatch(args.as_of):
        raise SystemExit("--as-of must be YYYY-MM-DD")
    root = Path(args.output_root).resolve()
    status_path = Path(args.status)
    if not status_path.is_absolute():
        status_path = root / status_path
    status = read_status(status_path)
    outputs = {
        root / "apps/jarvis/scenario-report.md": render_report(status, english=True, as_of=args.as_of),
        root / "apps/jarvis/scenario-report.cs.md": render_report(status, english=False, as_of=args.as_of),
    }
    mismatches = [path for path, text in outputs.items() if not path.exists() or path.read_text(encoding="utf-8") != text]
    if args.check:
        return 1 if mismatches else 0
    for path, text in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
