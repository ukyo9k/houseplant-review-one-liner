#!/usr/bin/env python3
"""Houseplant's one-line review of its caretaker.

The plant's verdict on three weeks of neglect: a single ice cube, a
windowsill facing a brick wall, and survival powered by spite rather
than gratitude. Writes that one line to entry.txt.
"""

import os
import sys

ENTRY = "One ice cube, three weeks of silence, and a windowsill facing a brick wall — I'm still alive out of spite, not gratitude."


def write_entry(output_dir: str) -> int:
    """Write the plant's one line to entry.txt, with no trailing newline.

    The gate counts characters, so the file holds exactly ENTRY and
    nothing else: no newline, no extra whitespace.
    """
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError as exc:
        print(f"error: could not write entry: {exc}", file=sys.stderr)
        return 1
    return 0


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return write_entry(output_dir)


if __name__ == "__main__":
    sys.exit(main())
