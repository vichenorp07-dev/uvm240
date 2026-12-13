"""Command line entry point."""
from src.config import settings
from src.repository import fetch_index
from src.graph import test_index, reverse_dependencies


def main():
    """Display reachable dependencies."""
    args = settings()
    try:
        reader = test_index if args.test else fetch_index
        names = reverse_dependencies(reader(args.repository), args.package,
                                     args.filter)
        for node in names:
            print(node)
    except (OSError, ValueError, KeyError) as error:
        raise SystemExit(f'Error: {error}') from error


if __name__ == '__main__':
    main()
