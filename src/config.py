"""Command line configuration."""
import argparse
import re
from pathlib import Path
from urllib.parse import urlparse
MIN_PRINTABLE = 32


def settings(argv=None):
    """Read and validate all user options."""
    parser = argparse.ArgumentParser(description='APT dependency graph')
    parser.add_argument('--package', required=True)
    parser.add_argument('--repository', required=True)
    parser.add_argument('--test', action='store_true')
    parser.add_argument('--output', default='graph.svg')
    parser.add_argument('--filter', default='')
    args = parser.parse_args(argv)
    pattern = r'[A-Z]+' if args.test else r'[a-z0-9][a-z0-9+.-]*'
    if not re.fullmatch(pattern, args.package):
        parser.error('invalid package name')
    if args.test:
        if not Path(args.repository).is_file():
            parser.error('test repository must be a file')
    else:
        url = urlparse(args.repository)
        if url.scheme not in ('http', 'https') or not url.netloc:
            parser.error('repository must be an HTTP(S) URL')
    output = Path(args.output)
    if output.suffix != '.svg' or not output.parent.is_dir():
        parser.error('output must be an SVG path in an existing directory')
    source = output.with_suffix('.dot')
    if output.is_dir() or source.is_dir():
        parser.error('invalid output destination')
    destinations = (output.resolve(), source.resolve())
    if Path(args.repository).resolve() in destinations:
        parser.error('invalid output destination')
    if any(ord(char) < MIN_PRINTABLE for char in args.filter):
        parser.error('filter must not contain control characters')
    return args
