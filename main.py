#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins entry for make.fun.

Writes the entry line to /output/entry.txt.
"""

import os

ENTRY = 'ETH slides to $1,340 tomorrow as a hawkish FOMC surprise extends ETF outflows and cracks $1,400 support. The call is dead on any hourly close above $1,485.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
