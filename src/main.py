"""Command line entry point."""
import subprocess
from src.config import settings
from src.repository import fetch_index
from src.graph import test_index, traverse
from src.visual import render


def main():
    """Build and render a dependency graph."""
    args = settings()
    try:
        reader = test_index if args.test else fetch_index
        graph = traverse(reader(args.repository), args.package, args.filter)
        render(graph, args.output)
        print(f'{len(graph)} packages; SVG: {args.output}')
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        raise SystemExit(f'Error: {error}') from error


if __name__ == '__main__':
    main()
