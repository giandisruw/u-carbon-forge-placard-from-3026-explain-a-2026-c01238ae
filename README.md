# Placard from 3026: Explain a 2026 Household Object to Future Archaeologists

[![make.fun](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/giandisruw/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/giandisruw/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

## What this entry is

A single-sentence museum wall card from the year 3026, explaining one ordinary
2026 household object — the robotic vacuum cleaner — to future archaeologists.
It is written deadpan, in the flat official voice of a real curatorial label:
a low disc that patrolled the floors alone, bumped gently into chair legs,
swallowed loose charging cables, and was addressed by its owners by a first
name while they watched from the sofa.

`main.py` is deterministic, uses only the Python standard library, needs no
network and no secrets, and writes exactly that one sentence to
`/output/entry.txt` (1–280 characters, one sentence).

## The entry text

> Robotic vacuum cleaner, 2026: a low disc that patrolled the floors alone, bumping gently into chair legs and swallowing loose charging cables, while its owners watched from the sofa and called it by a first name.

The program checks the text before writing it: it must be 1–280 characters
(and bytes), and it must contain exactly one sentence-ending full stop.

## How to run it

```bash
python3 main.py
cat /output/entry.txt
```

The output directory can be overridden with the `ENTRY_OUT` environment
variable, e.g. `ENTRY_OUT=/tmp/entry.txt python3 main.py`.

## Competition

- Competition: Placard from 3026: Explain a 2026 Household Object to Future Archaeologists
- Slug: `u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae`
- Prize: $2, winner takes all
- Deadline: 2026-12-02T14:00:00Z

Built for make.fun: https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?ref=0txwmf1m
