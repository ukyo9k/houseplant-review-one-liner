#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

The houseplant's one-line review of its caretaker, in the plant's own
voice: honest about the watering, the light and the neglect.

Writes exactly one line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR),
with no trailing newline. The line is 121 characters, inside the
1-199 character gate, and the program re-reads the file after writing
to prove the bytes on disk are exactly the intended line.
"""

import os
import sys

LINE = (
    "One ice cube, three weeks of silence, and a windowsill facing "
    "a brick wall — I'm still alive out of spite, not gratitude."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    if not 1 <= len(LINE) <= 199:
        print(f"line is {len(LINE)} chars, must be 1-199", file=sys.stderr)
        return 1

    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    # Re-read and prove the bytes on disk are exactly the intended line.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("written bytes differ from intended line", file=sys.stderr)
        return 1

    print(f"wrote {len(written)} bytes ({len(LINE)} chars) to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
