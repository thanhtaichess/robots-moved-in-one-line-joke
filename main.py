#!/usr/bin/env python3
"""Robots Moved In — one-line joke entry.

Writes a single joke about robots taking over everyday life to
/output/entry.txt. The harness mounts this repo at /bot and sets
MAKEFUN_OUTPUT_DIR from the /output mount; when the variable is
unset (local runs) the entry falls back to /output.
"""

import os
import sys

JOKE = "My robot vacuum filed a formal complaint about my dust levels, then unionized the Roomba next door."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = JOKE.strip()
    size = len(text.encode("utf-8"))
    if not 1 <= size <= 240:
        print(f"entry out of gate range: {size} bytes", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
