"""Command-line interface for the Japanese spacing tool."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .spacing import add_spaces, format_markdown


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Add spaces around Latin tokens adjacent to Japanese characters. "
            "Markdown code and link destinations are left unchanged."
        )
    )
    parser.add_argument("paths", nargs="*", type=Path, help="Files to process")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--write",
        action="store_true",
        help="Update files in place instead of writing to standard output",
    )
    mode.add_argument(
        "--check",
        action="store_true",
        help="Report files that would change and exit with status 1",
    )
    return parser.parse_args()


def _format_file(path: Path, original: str) -> str:
    if path.suffix.lower() == ".md":
        return format_markdown(original)
    return add_spaces(original)


def main() -> int:
    args = _parse_args()
    paths: list[Path] = args.paths

    if not paths:
        if args.write or args.check:
            print("No input file was provided.", file=sys.stderr)
            return 2
        sys.stdout.write(add_spaces(sys.stdin.read()))
        return 0

    if not args.write and not args.check and len(paths) > 1:
        print(
            "Multiple files require --write or --check to avoid ambiguous output.",
            file=sys.stderr,
        )
        return 2

    changed = False
    for path in paths:
        try:
            original = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            return 2

        formatted = _format_file(path, original)
        if formatted == original:
            continue

        changed = True
        if args.write:
            try:
                path.write_text(formatted, encoding="utf-8")
            except (OSError, UnicodeError) as error:
                print(f"{path}: {error}", file=sys.stderr)
                return 2
        elif args.check:
            print(path)
        else:
            sys.stdout.write(formatted)
            return 0

    if args.write or args.check:
        return int(args.check and changed)

    sys.stdout.write(original)
    return 0
