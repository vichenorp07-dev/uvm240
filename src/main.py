"""Command line entry point."""
from src.config import settings
from src.repository import fetch_index


def main():
    """Display direct dependencies."""
    args = settings()
    try:
        graph = fetch_index(args.repository)
        print('\n'.join(graph[args.package]))
    except (OSError, ValueError, KeyError) as error:
        raise SystemExit(f'Error: {error}') from error


if __name__ == '__main__':
    main()
