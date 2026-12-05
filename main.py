#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3 — make.fun entry.

Writes a single short ETH forecast for tomorrow to /output/entry.txt:
a concrete price call, the causal thesis behind it, and a precise,
checkable invalidation level. Pure standard library only.
"""

import os

ENTRY = (
    "ETH closes tomorrow near $1,380, bouncing off the $1,300 shelf. "
    "Today's $3.76B liquidation cascade flushed leveraged longs and printed "
    "a $1,243 low, but the dump ran on forced selling, not fresh spot supply "
    "-- ETF outflows slowed to $155M and $37B of volume shows real bids "
    "absorbing it. Shorts crowded below $1,400 will cover into the "
    "$1,300-$1,350 bid wall, squeezing price back toward $1,380-$1,420. "
    "Wrong if ETH closes below $1,243: that breaks the liquidation low and "
    "opens a straight run at $1,150."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"entry must be 1-600 chars, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
