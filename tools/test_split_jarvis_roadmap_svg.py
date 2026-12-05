from __future__ import annotations

import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import split_jarvis_roadmap_svg as splitter


class RoadmapSplitTests(unittest.TestCase):
    def test_split_preserves_valid_svg_and_uses_small_pages(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "roadmap.svg"
            source.write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 200" width="100" height="200">'
                '<title>source</title><desc>source</desc><style>.background{fill:white}.title{font-size:10px}</style>'
                '<rect class="background" x="0" y="0" width="100" height="200"/>'
                '<text class="title" x="2" y="20">top</text>'
                '<rect class="roadmap-card" x="2" y="90" width="90" height="30"/>'
                '<g transform="translate(10 180)"><circle cy="0" r="5"/></g></svg>',
                encoding="utf-8",
            )
            outputs = splitter.split_svg(source, page_height=100, overlap=10)
        self.assertEqual(len(outputs), 2)
        for name, text in outputs:
            self.assertTrue(name.endswith(".svg"))
            root = ET.fromstring(text)
            self.assertEqual(root.tag.rsplit("}", 1)[-1], "svg")
            self.assertIn("viewBox", root.attrib)
            self.assertIn("Roadmap page", "".join(root.itertext()))
            self.assertIn(".small { font-size: 16px; }", "".join(root.itertext()))
            self.assertIn("scale(1 1.1)", text)

    def test_unknown_nodes_are_kept_on_a_page(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "roadmap.svg"
            source.write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">'
                '<style>.background{fill:white}</style><metadata>provenance</metadata></svg>',
                encoding="utf-8",
            )
            outputs = splitter.split_svg(source, page_height=10, overlap=0)
        self.assertEqual(len(outputs), 1)
        self.assertIn("provenance", outputs[0][1])

    def test_extract_chapters_with_inline_node_descriptions(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "roadmap.svg"
            source.write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 200">'
                '<style>.background{fill:white}</style>'
                '<rect class="roadmap-group-header" x="0" y="0" width="100" height="10"/>'
                '<text class="label" x="2" y="8">Test area</text>'
                '<rect data-source-chapter-id="T0" x="0" y="20" width="100" height="10">'
                '<title>Zdrojový název kapitoly: T0 — Test chapter</title></rect>'
                '<text class="small" x="80.0" y="25">Uzel T0 — Chapter description.</text>'
                '<text class="small" x="1420.0" y="25">1/1 s implementační evidencí · 1 ověřeno · Ověřeno</text>'
                '<rect class="roadmap-item-row" x="0" y="30" width="100" height="20">'
                '<title>Technický podklad řezu: test-source</title></rect>'
                '<g class="report-icon report-icon-complete" aria-label="Ověřeno: hotovo"/>'
                '<text class="label" x="2" y="40">T0.1</text>'
                '<text class="small" x="168.0" y="40">Node description.</text>'
                '<text class="small" x="1420.0" y="40">Ověřeno</text>'
                '</svg>',
                encoding="utf-8",
            )
            chapters, legend = splitter.extract_chapters(source, page_height=100)
            markdown = splitter._chapter_markdown(
                chapters[0],
                chapter_number=1,
                chapter_total=1,
                legend=legend,
            )
            node_graphs = splitter.split_node_graphs(source, chapters)
        self.assertEqual(len(chapters), 1)
        self.assertEqual(chapters[0].title, "Test area")
        self.assertEqual(chapters[0].nodes[0].node_id, "T0")
        self.assertEqual(chapters[0].nodes[0].title, "Test chapter")
        self.assertEqual(chapters[0].nodes[0].description, "Chapter description.")
        self.assertEqual(chapters[0].nodes[0].cuts[0].cut_id, "T0.1")
        self.assertEqual(chapters[0].nodes[0].cuts[0].source, "test-source")
        self.assertIn("## Legenda stavů", markdown)
        self.assertIn("Chapter description.", markdown)
        self.assertIn("## Uzel T0", markdown)
        self.assertIn("Graf uzlu", markdown)
        self.assertEqual(len(node_graphs), 1)
        self.assertEqual(node_graphs[0][0], "roadmap-node-graphs/T0.svg")
        self.assertIn("T0.1", node_graphs[0][1])
        self.assertIn('class="roadmap-item-row"', node_graphs[0][1])


if __name__ == "__main__":
    unittest.main()
