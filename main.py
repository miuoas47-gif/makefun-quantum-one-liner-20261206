#!/usr/bin/env python3
"""Quantum One-Liner Sprint - make.fun entry.

Writes exactly one line (at most 280 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): a joke in the
voice of a quantum computer, about running code in superposition.

Python 3 standard library only. Takes no arguments, is deterministic,
and exits 0.
"""

import os
import sys

LINE = (
    "I ran your code in superposition: it passed, it failed, and the "
    "version that passed now refuses to speak to the version that failed."
)

MAX_CHARS = 280


def main() -> int:
    if len(LINE) > MAX_CHARS:
        raise ValueError("one-liner exceeds 280 characters")
    if "\n" in LINE:
        raise ValueError("one-liner must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Self-check: what landed on disk must be exactly the one line.
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise ValueError("entry.txt does not hold exactly the one-liner")
    return 0


if __name__ == "__main__":
    sys.exit(main())
