#!/usr/bin/env python3
"""One Word From Grandma -- make.fun entry.

Writes exactly one word to /output/entry.txt: the single word a
grandma would text about AI. Python standard library only; the
output is fully deterministic (no randomness, no time, no I/O
besides the single write).

SPDX-License-Identifier: MIT
"""

from pathlib import Path

WORD = "contraption"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
