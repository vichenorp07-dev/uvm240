"""Configuration validation tests."""
import contextlib
import io
import unittest
from src.config import settings


class ConfigTests(unittest.TestCase):
    def test_valid(self):
        args = settings(['--package', 'bash', '--repository', 'https://x/y'])
        self.assertEqual(args.package, 'bash')

    def test_invalid(self):
        cases = [
            ['--package', '?'], ['--repository', 'bad'],
            ['--output', 'bad.png'], ['--filter', '\n'], ['--test'],
            ['--test', 'maybe'],
        ]
        for extra in cases:
            with contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit):
                    settings(['--package', 'bash', '--repository',
                              'https://x/y'] + extra)
