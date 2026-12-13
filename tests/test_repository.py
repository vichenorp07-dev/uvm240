"""Debian metadata parsing tests."""
import unittest
from src.repository import parse_index


class RepositoryTests(unittest.TestCase):
    def test_dependencies(self):
        text = ('Package: a\nPre-Depends: c\nDepends: b (>= 1),\n'
                ' d:any | e\n\nPackage: b\n')
        self.assertEqual(parse_index(text), {'a': ['c', 'b', 'd', 'e'],
                                             'b': []})
