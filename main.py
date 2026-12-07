#!/usr/bin/env python3
"""Entry for make.fun bounty: What You'd Do With Your Last $100.

Writes one line (1-280 chars) to /output/entry.txt.
Uses $MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os

LINE = (
    "I'd spend my last $100 on a bus ticket home, because every bad "
    "decision I've ever made started with staying somewhere I didn't belong."
)


def main():
    # Gate: the entry must be 1-280 chars of UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local fallback for testing when /output is not writable.
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
