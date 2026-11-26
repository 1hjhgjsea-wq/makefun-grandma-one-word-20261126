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
    # Guard: the entry must be exactly one word, within the gate's
    # length limits (1-30 UTF-8 characters, not only whitespace).
    if not WORD or len(WORD) > 30 or WORD != WORD.strip() or any(ch.isspace() for ch in WORD):
        raise SystemExit(f"invalid entry word: {WORD!r}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(WORD, encoding="utf-8")
    # Verify: read back what was written and compare it to WORD.
    if OUTPUT_PATH.read_text(encoding="utf-8") != WORD:
        raise SystemExit("verification failed: written entry does not match WORD")


if __name__ == "__main__":
    main()
