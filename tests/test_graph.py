"""Graph algorithm tests."""
import unittest
from src.graph import test_index, traverse


class GraphTests(unittest.TestCase):
    def setUp(self):
        self.index = test_index('examples/graph.json')

    def test_cycle(self):
        graph = traverse(self.index, 'A')
        self.assertEqual(list(graph), ['A', 'B', 'D', 'C'])
        self.assertEqual(graph['D'], ['B'])

    def test_filter(self):
        self.assertEqual(traverse(self.index, 'A', 'D'),
                         {'A': ['B', 'C'], 'B': [], 'C': []})

    def test_isolated(self):
        self.assertEqual(traverse(self.index, 'E'), {'E': []})

    def test_missing(self):
        with self.assertRaises(ValueError):
            traverse(self.index, 'Z')

    def test_reverse(self):
        from src.graph import reverse_dependencies
        self.assertEqual(set(reverse_dependencies(self.index, 'D')),
                         {'A', 'B', 'C'})
        self.assertEqual(reverse_dependencies(self.index, 'E'), [])
        self.assertEqual(set(reverse_dependencies(self.index, 'D', 'B')),
                         {'A', 'C'})
