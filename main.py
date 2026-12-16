#!/usr/bin/env python3
"""Validator for the 2 AM three-ingredient snack.

Vanilla ice cream, hot coffee and crushed pretzels: bitter, sweet,
salty and crunchy in one mug, with nothing to cook and one spoon to
wash. This program enforces the 600-character gate, checks exactly
the three named ingredients appear, and bans extra-ingredient words
that would quietly break the three-ingredient rule."""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY = HERE / "entry.txt"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
CAP = 600
REQUIRED = ('vanilla ice cream', 'hot strong coffee', 'crushed pretzels', 'one mug to wash')
STOCK = ('cinnamon', 'whipped cream', 'chocolate sauce', 'sea salt', 'caramel drizzle')


def audit(line: str) -> list[str]:
    problems = []
    if "\n" in line or "\r" in line:
        problems.append("one line only")
    if not 1 <= len(line) <= CAP:
        problems.append(f"{len(line)} chars, cap is {CAP}")
    for phrase in REQUIRED:
        if phrase not in line:
            problems.append(f"required beat missing: {phrase}")
    for stock in STOCK:
        if stock in line.lower():
            problems.append(f"stock phrasing banned: {stock}")
    if line.count("Ingredients:") != 1:
        problems.append("name the ingredients once, plainly")
    problems.extend(affogato_polish(line))
    return problems


def affogato_polish(line: str) -> list[str]:
    """Second pass: a half-awake cook must see three ingredients, then steps."""
    notes = []
    words = line.split()
    if not 40 <= len(words) <= 62:
        notes.append("recipe length: complete, but no midnight essay")
    if line.count("Ingredients:") != 1:
        notes.append("the ingredient list is introduced exactly once")
    if line.index("vanilla ice cream") > line.index("crushed pretzels"):
        notes.append("ice cream first, pretzel rubble last, as served")
    if "  " in line:
        notes.append("single spaces on the recipe card")
    if not line.endswith("one mug to wash."):
        notes.append("finish with the cleanup promise: one mug")
    if "eat at once" not in line:
        notes.append("say to eat at once, before the crunch softens")
    if line.count("mug") != 2:
        notes.append("the mug appears twice: serving vessel and washing-up")
    return notes


def main() -> int:
    line = ENTRY.read_text(encoding="utf-8")
    problems = audit(line)
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "entry.txt").write_text(line, encoding="utf-8")
    if (OUT / "entry.txt").read_bytes() != ENTRY.read_bytes():
        raise SystemExit("round-trip check failed: output bytes differ")
    print(f"OK: {len(line)} chars, affogato crunch, one mug -> {OUT / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
