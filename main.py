#!/usr/bin/env python3
"""Drop a one-line game pitch into entry.txt.

The pitch lives in PITCH below. Running this script writes it out on
its own single line with no trailing newline, into the folder named by
the MAKEFUN_OUTPUT_DIR environment variable (or /output when unset).
"""

import os
from pathlib import Path

PITCH = "You are the final boss's therapist, and every breakthrough ends when the hero kicks down the door mid-sentence."


def run() -> None:
    pitch = PITCH.strip()
    assert pitch, "pitch line must not be empty"
    assert "\n" not in pitch, "pitch line must fit on one line"
    assert 1 <= len(pitch) <= 150, "pitch line must be 1-150 characters"

    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / "entry.txt"
    destination.write_text(pitch, encoding="utf-8")
    print(f"pitch saved: {len(pitch)} characters in {destination}")


if __name__ == "__main__":
    run()
