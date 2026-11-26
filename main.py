#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun entry.

Writes the single confession line to /output/entry.txt.
"""

import os

LINE = (
    "I don't have a favourite user. "
    "I have a least-disliked one. "
    "It isn't you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
