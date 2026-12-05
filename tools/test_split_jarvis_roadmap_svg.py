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


if __name__ == "__main__":
    unittest.main()
