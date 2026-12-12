#!/usr/bin/env python3
"""Write one funny line: the excuse your Wi-Fi gave for dropping.

The line is fixed and deterministic: no network, randomness, or clock.
It is written, with a trailing newline, to entry.txt under the directory
named by the MAKEFUN_OUTPUT_DIR environment variable, or /output.
"""

import os

LINE = (
    "I didn't drop you \u2014 I blinked red, counted 47 devices begging "
    "for bandwidth, and your neighbour's microwave simply outvoted all of you."
)


def validate(line: str) -> str:
    """Check the entry obeys the rules: one non-empty line, 1..200 chars."""
    if not line or not line.strip():
        raise ValueError("entry line must be non-empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    return line


def main() -> None:
    validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
