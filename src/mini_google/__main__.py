"""Command-line entry point: `python -m mini_google`."""

from mini_google import __version__


def main() -> None:
    print(f"mini-google {__version__}")


if __name__ == "__main__":
    main()
