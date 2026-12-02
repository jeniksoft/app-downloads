from __future__ import annotations

import json
import unittest
import tempfile
from pathlib import Path

import generate_jarvis_scenario_report as report


class ScenarioReportTests(unittest.TestCase):
    def test_block_state_requires_all_scenarios_for_pass(self) -> None:
        block = {"total": 10, "status_counts": {"PASS": 9, "NOT_RUN": 1, "FAIL": 0, "UNKNOWN": 0, "DIRTY": 0}}
        self.assertEqual(report.block_status(block), "NOT_RUN")

    def test_report_contains_dual_model_gate_and_private_data_boundary(self) -> None:
        status = {
            "schema": "maunder.jarvis.single-computer-scenario-status.v1",
            "source_revision": "opaque",
            "total_scenarios": 10,
            "next_scenario": "F01",
            "status_counts": {"PASS": 1, "NOT_RUN": 9, "FAIL": 0, "UNKNOWN": 0, "DIRTY": 0},
            "blocks": [{"id": "F00-F09", "total": 10, "status_counts": {"PASS": 1, "NOT_RUN": 9, "FAIL": 0, "UNKNOWN": 0, "DIRTY": 0}}],
        }
        text = report.render_report(status, english=True, as_of="2026-12-02")
        self.assertIn("cloud-model pass is provisional", text)
        self.assertIn("Prompts, host paths", text)
        self.assertIn("F00-F09", text)

    def test_read_status_rejects_legacy_snapshot_without_runtime_attestation(self) -> None:
        legacy = {
            "schema": "maunder.jarvis.single-computer-scenario-status.v1",
            "source_revision": "legacy",
            "total_scenarios": 0,
            "status_counts": {"PASS": 0, "NOT_RUN": 0, "FAIL": 0, "UNKNOWN": 0, "DIRTY": 0},
            "blocks": [],
        }
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "scenario-status.json"
            path.write_text(json.dumps(legacy), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "freshness attestation"):
                report.read_status(path)

    def test_read_status_accepts_runtime_attested_snapshot(self) -> None:
        status = {
            "schema": "maunder.jarvis.single-computer-scenario-status.v1",
            "source_revision": "catalog-revision",
            "generated_utc": "2026-12-02T09:00:00Z",
            "total_scenarios": 1,
            "status_counts": {"PASS": 1, "NOT_RUN": 0, "FAIL": 0, "UNKNOWN": 0, "DIRTY": 0},
            "passed_scenarios": ["F00"],
            "scenarios": [{"id": "F00", "status": "PASS", "block": "F00-F09"}],
            "blocks": [{"id": "F00-F09", "total": 1, "passed": 1, "status_counts": {"PASS": 1, "NOT_RUN": 0, "FAIL": 0, "UNKNOWN": 0, "DIRTY": 0}}],
            "freshness": {
                "schema": "jarvis.scenario-public-freshness.v1",
                "attested_by_runtime": True,
                "canonical_ledger": True,
                "catalog_source_revision": "catalog-revision",
                "evidence_ledger_sha256": "a" * 64,
            },
        }
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "scenario-status.json"
            path.write_text(json.dumps(status), encoding="utf-8")
            self.assertEqual(report.read_status(path)["total_scenarios"], 1)


if __name__ == "__main__":
    unittest.main()
