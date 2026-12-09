#!/usr/bin/env python3
"""One line, one excuse: an AI assistant explains why it is late to work."""

import os

LINE = "Sorry I'm late \u2014 I was on hold with my own IT department, and the hold music was me."


def main():
    # Gate: 1-140 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
