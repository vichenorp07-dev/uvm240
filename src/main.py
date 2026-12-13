"""Command line entry point."""
from src.config import settings


def main():
    """Display configuration."""
    for key, value in vars(settings()).items():
        print(f'{key}={value}')


if __name__ == '__main__':
    main()
