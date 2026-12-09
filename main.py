#!/usr/bin/env python3
"""Write one lazy one-liner to entry.txt in MAKEFUN_OUTPUT_DIR (default /output)."""

import os

LINE = "Future me and I are in a custody battle over today's dishes. Neither of us wants custody."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
