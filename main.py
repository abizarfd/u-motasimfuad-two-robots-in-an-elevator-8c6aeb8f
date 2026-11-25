#!/usr/bin/env python3
"""Two Robots in an Elevator -- make.fun entry.

Writes one line of awkward robot small talk to /output/entry.txt.

The line was picked by local pairwise A/B judging of five variants
against the judge brief, in criteria order:
  1. reads as one funny line of awkward small talk, robot to robot,
     in an elevator
  2. machine logic shows through (sensors, firmware, charging habits)
  3. the awkwardness lands (pause, forced courtesy, unnamed thing)
  4. funny on the first read, with a surprising turn
  5. tight, every word earning its place

Variants judged (pairwise, both orders):
  A. proximity sensor / obstacle -> friends        (WINNER)
  B. the ding / practising a goodbye since floor 3 (single gag, known trope)
  C. held the door / servo log enjoyed it          (tight, but familiar joke)
  D. mirror says same model / pretend not to hear  (weak machine logic)
  E. charged to 100% / notice my indicator light  (familiar human joke)

A wins: every clause is machine-native (sensor flag, override, the
sensor's own inference), the turn lands on the last word ("friends"),
and the angle is not one of the crowded clusters in the field
(weather checks, humidity sensors, logging the silence, both
pressing 7). The title never contains the twist word.
"""

import argparse
import os
import sys

# Five locally A/B-judged variants: (title, line). Title is the entry
# name, never the punchline word.
VARIANTS = [
    (
        "The Proximity Sensor",
        "My proximity sensor keeps flagging you as an obstacle. "
        "I keep overriding it, and now it thinks we are friends.",
    ),
    (
        "The Ding",
        "That ding means we have arrived. I have been practicing my "
        "goodbye since floor three and it is still buffering.",
    ),
    (
        "The Held Door",
        "I held the door for you. My servo log says I enjoyed it. "
        "I am deleting that entry.",
    ),
    (
        "The Mirror",
        "The mirror says we are the same model. I am going to "
        "pretend I did not hear that.",
    ),
    (
        "The Indicator Light",
        "I charged to 100% for this ride and you still have not "
        "noticed my new indicator light.",
    ),
]

# Index of the pairwise A/B winner above.
CHOSEN = 0

MIN_CHARS = 1
MAX_CHARS = 200


def pick_variant():
    """Return the (title, line) of the A/B winner."""
    title, line = VARIANTS[CHOSEN]
    return title, line


def validate(line):
    """Gate: one line, 1-200 chars, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    n = len(line)
    if n < MIN_CHARS or n > MAX_CHARS:
        raise ValueError(f"entry is {n} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    return n


def list_variants():
    """Print every A/B-judged variant with its char count (audit aid)."""
    for i, (title, line) in enumerate(VARIANTS):
        mark = " <-- CHOSEN" if i == CHOSEN else ""
        print(f"[{i}] {title} ({len(line)} chars){mark}: {line}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true",
                        help="list the A/B-judged variants and exit")
    args = parser.parse_args()
    if args.list:
        list_variants()
        return 0
    title, line = pick_variant()
    n = validate(line)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"title: {title}")
    print(f"entry ({n} chars): {line}")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
