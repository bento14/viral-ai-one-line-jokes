#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes a single original one-line joke to /output/entry.txt.
The joke is a string literal in this file: no network, no secrets,
no reads outside the repository.
"""

import os

JOKE = "I asked the AI for a joke, and it just read my search history out loud."

assert "\n" not in JOKE, "entry must be a single line"
assert 1 <= len(JOKE) <= 280, "entry must be 1-280 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
