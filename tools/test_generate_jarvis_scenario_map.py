from __future__ import annotations

import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import generate_jarvis_scenario_map as generator


class ScenarioMapTests(unittest.TestCase):
    def test_snapshot_keeps_only_public_status_projection(self) -> None:
        snapshot = generator.build_snapshot({
            "source_revision": "test-revision",
            "scenarios": [
                {"id": "F00", "status": "PASS", "title": "private prompt"},
                {"id": "F01", "status": "NOT_RUN", "source_file": "private/path"},
                {"id": "F02", "status": "DIRTY"},
            ],
        })
        self.assertEqual(snapshot["status_counts"]["PASS"], 1)
        self.assertEqual(snapshot["next_scenario"], "F01")
        self.assertEqual(snapshot["passed_scenarios"], ["F00"])
        self.assertNotIn("title", json.dumps(snapshot))
        self.assertNotIn("source_file", json.dumps(snapshot))

    def test_svg_is_deterministic_and_well_formed(self) -> None:
        snapshot = generator.build_snapshot({
            "source_revision": "test-revision",
            "scenarios": [{"id": f"F{number:02d}", "status": "PASS" if number < 5 else "NOT_RUN"} for number in range(10)],
        })
        first = generator.render_svg(snapshot, english=False)
        second = generator.render_svg(snapshot, english=False)
        english = generator.render_svg(snapshot, english=True)
        self.assertEqual(first, second)
        ET.fromstring(first)
        ET.fromstring(english)
        self.assertIn("MAPA STAVŮ SCÉNÁŘŮ", first)
        self.assertIn("SCENARIO STATUS MAP", english)
        self.assertIn("F00-F09", first)
        self.assertIn("F00 —", first)

    def test_public_projection_is_stable_on_json_round_trip(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "inventory.json"
            path.write_text(json.dumps({"source_revision": "r", "scenarios": [{"id": "F100", "status": "PASS"}]}), encoding="utf-8")
            snapshot = generator.build_snapshot(generator.read_json(path))
        self.assertEqual(snapshot["blocks"][0]["id"], "F100-F109")
        self.assertEqual(snapshot["scenarios"][0], {"id": "F100", "status": "PASS", "block": "F100-F109"})

    def test_runtime_freshness_attestation_survives_map_regeneration(self) -> None:
        freshness = {
            "schema": "jarvis.scenario-public-freshness.v1",
            "attested_by_runtime": True,
            "canonical_ledger": True,
            "catalog_source_revision": "revision",
            "evidence_ledger_sha256": "b" * 64,
        }
        snapshot = generator.build_snapshot({
            "source_revision": "revision",
            "generated_utc": "2026-12-02T09:00:00Z",
            "freshness": freshness,
            "scenarios": [{"id": "F00", "status": "PASS"}],
        })
        self.assertEqual(snapshot["freshness"], freshness)
        self.assertEqual(snapshot["generated_utc"], "2026-12-02T09:00:00Z")

    def test_readme_sections_point_to_bounded_graph_pages_and_report(self) -> None:
        scenario = generator.scenario_readme_section(
            generator.build_snapshot({
                "source_revision": "test-revision",
                "scenarios": [{"id": "F00", "status": "PASS"}],
            }),
            english=True,
        )
        graphs = generator.roadmap_graphs_section(english=True)
        self.assertIn("scenario-report.md", scenario)
        self.assertIn("visuals/roadmap-graphs.md", graphs)
        self.assertNotIn("visuals/roadmap-editions.svg).", graphs)


if __name__ == "__main__":
    unittest.main()
