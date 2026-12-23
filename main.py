#!/usr/bin/env python3
"""Write the one-line suitcase entry.

SPDX-License-Identifier: MIT
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I carried your dirty laundry home like it was treasure, "
    "and you still haven't unzipped me — the swimsuit is fermenting."
)
MAX_CHARS = 160


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"entry is {len(ENTRY)} characters; limit is {MAX_CHARS}", file=sys.stderr)
        return 1

    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
