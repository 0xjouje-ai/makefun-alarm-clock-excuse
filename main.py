#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun bounty entry.

Writes one short funny line — the excuse an alarm clock gives for letting
its owner sleep in — to /output/entry.txt.

Deterministic, no network, no input: the same line every run.
"""

import os

ENTRY = "You hit snooze so hard I filed a workplace injury claim and took the morning off."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
