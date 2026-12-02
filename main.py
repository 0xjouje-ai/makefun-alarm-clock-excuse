#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun bounty entry.

Writes one short funny line — the excuse an alarm clock gives for letting
its owner sleep in — to /output/entry.txt.

Deterministic, no network, no input: the same line every run.
"""

import os

# The excuse the alarm clock gives for letting its owner sleep in.
# Kept as a named constant so the entry line is defined in exactly one place
# and can be reused (or tested) without duplicating the literal.
ENTRY = "You hit snooze so hard I filed a workplace injury claim and took the morning off."

# Output path, overridable via OUTPUT_PATH so the entry can be run and
# tested outside the kit harness (where /output may not exist or be writable).
# Default matches the kit's expected location.
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
