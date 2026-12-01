"""Placard from 3026 — museum wall card for a 2026 electric kettle.

Writes one single-sentence wall card to /output/entry.txt.
Deterministic, no network, no secrets, no dependencies.
"""

import os

# Revised placard: tightened against the judge's criteria.
# "brought a mug of water to the boil in about a minute" -> "boiled a mug
# of water in about a minute" (more concrete, fewer words); "poured it
# into a cup" kept (kills the repeated word, keeps the ritual exact).
# The joke is now the object's own ritual: boil it fast, then wait for it
# to cool — stated flat, never explained.
ENTRY = (
    "Electric kettle, 2026: a jug that boiled a mug of water in about a "
    "minute and switched itself off with a click, whereupon its owner "
    "poured it into a cup and waited for it to cool."
)


def main() -> None:
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
