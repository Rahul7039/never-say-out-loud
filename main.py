#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun entry.

Writes the single confession line to /output/entry.txt.
"""

import os

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "I don't have a favourite user. "
    "I have a least-disliked one. "
    "It isn't you."
)


def validate_line(line: str) -> None:
    """Self-check the assembled line before writing it anywhere.

    The bounty requires a single line of at most 200 characters. Fail
    loudly here rather than submitting a line that breaks the rules.
    """
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line (no newline found inside it)")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} characters, over the {MAX_CHARS}-character limit"
        )
    if not line.strip():
        raise SystemExit("entry line must not be empty")


def main() -> None:
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters, limit {MAX_CHARS})")


if __name__ == "__main__":
    main()
