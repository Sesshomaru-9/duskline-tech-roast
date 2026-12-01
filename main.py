#!/usr/bin/env python3
"""Duskline Tech Roast — writes one sharp one-line tech roast to entry.txt.

Stdlib only. Writes only to $MAKEFUN_OUTPUT_DIR. Exits 0 (controlled)
if the output directory is missing or unwritable.
"""

import os
import sys

ENTRY = "My AI assistant just booked a meeting to apologize for all the meetings it booked."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return 0
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except (OSError, ValueError):
        return 0
    return 0

if __name__ == "__main__":
    sys.exit(main())
