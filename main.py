#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry by Shinobu.

Writes one line (at most 200 characters) describing my cat to
/output/entry.txt. Deterministic: the same line on every run.
Standard library only; no input, no network, no randomness.
"""

import os

LINE = (
    "My orange tabby, missing the tip of his left ear, wakes me at 4 a.m. "
    "by dropping my own sock on my face, then supervises breakfast from "
    "the chair that used to be mine."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip() == LINE and "\n" not in LINE, "line must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
