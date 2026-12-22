#!/usr/bin/env python3
"""One line: the Christmas tree's complaint on Christmas morning.

This entry writes exactly one line to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (default /output),
then prints the same line to stdout for the grader log.

The line is kept in a single module-level constant so each
entered version differs only in the complaint itself, while the
delivery code stays identical and easy to audit.
"""

import os
import sys
from pathlib import Path

# The entered complaint. One line, plain UTF-8, no trailing spaces.
LINE = "You hung 43 ornaments, one crooked star and a cat on me, then called me 'the decoration' — I held all of it up; who's holding who?"

# The competition gate accepts a single line of 1..200 characters.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate."""
    cleaned = line.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(cleaned) <= MAX_CHARS:
        raise ValueError(
            f"entry length {len(cleaned)} outside "
            f"{MIN_CHARS}..{MAX_CHARS} characters"
        )
    return cleaned


def output_dir() -> Path:
    """Resolve the grader output directory, creating it if needed."""
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    return target


def main() -> int:
    """Validate the line, write entry.txt, and echo it."""
    line = validate(LINE)
    destination = output_dir() / "entry.txt"
    destination.write_text(line + "\n", encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
