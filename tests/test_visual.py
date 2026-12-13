"""DOT and SVG output tests."""
import tempfile
import unittest
from pathlib import Path
from src.visual import dot_source, render


class VisualTests(unittest.TestCase):
    def test_dot(self):
        self.assertIn('"A" -> "B";', dot_source({'A': ['B'], 'B': []}))

    def test_svg(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'graph.svg'
            render({'A': ['B'], 'B': []}, path)
            self.assertIn('<svg', path.read_text())
