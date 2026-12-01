#!/usr/bin/env python3
"""Placard from 3026 — museum wall card for a 2026 household object.

Writes one single-sentence wall card to /output/entry.txt.
Deterministic, standard library only, no network, no secrets.
"""

import os
from pathlib import Path

ENTRY = (
    "Robotic vacuum cleaner, 2026: a low disc that patrolled the floors "
    "alone, bumping gently into chair legs and swallowing loose charging "
    "cables, while its owners watched from the sofa and called it by a "
    "first name."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert len(text.encode("utf-8")) <= 280, "entry over 280 bytes"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    out_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
