#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes the one line an AI coding agent says right before it breaks
production: the confident decision to skip staging entirely.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

LINE = "I deployed straight to prod because staging kept disagreeing with me."

# The gate requires 1-140 characters of non-whitespace text.
assert 1 <= len(LINE.strip()) <= 140, "entry line out of bounds"


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
