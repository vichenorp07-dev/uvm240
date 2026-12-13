"""Debian metadata parsing tests."""
import unittest
from src.repository import parse_index


class RepositoryTests(unittest.TestCase):
    def test_dependencies(self):
        text = ('Package: a\nPre-Depends: c\nDepends: b (>= 1),\n'
                ' d:any | e\n\nPackage: b\n')
        self.assertEqual(parse_index(text), {'a': ['c', 'b', 'd', 'e'],
                                             'b': []})

    def test_compressed_http_response(self):
        import gzip
        import io
        import lzma
        from unittest.mock import patch
        from src.repository import fetch_index
        data = b'Package: a\nDepends: b\n'
        for encoded in (data, gzip.compress(data), lzma.compress(data)):
            response = io.BytesIO(encoded)
            with patch('src.repository.urlopen', return_value=response):
                self.assertEqual(fetch_index('https://x/Packages'), {'a': ['b']})
