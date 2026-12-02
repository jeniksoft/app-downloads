from __future__ import annotations

import unittest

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


if __name__ == "__main__":
    unittest.main()
