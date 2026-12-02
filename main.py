#!/usr/bin/env python3
"""Pitch a Game in One Line — the final boss's therapist.

Writes the chosen one-line game pitch to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). Standard library only.
"""

import os
import sys

ENTRY = (
    "You are the final boss's therapist, and every breakthrough "
    "ends when the hero kicks down the door mid-sentence."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the entry is exactly one line.
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    chars = len(ENTRY)
    print(f"wrote {path}: {chars} chars")
    assert 1 <= chars <= 150, f"entry must be 1-150 chars, got {chars}"
    assert ENTRY.strip(), "entry must not be all whitespace"
    print("self-check OK: 1-150 chars, non-blank, UTF-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
