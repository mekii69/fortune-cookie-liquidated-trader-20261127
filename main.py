#!/usr/bin/env python3
"""Fortune cookie for the liquidated trader.

Writes a single fortune-cookie line, at most 20 words of plain text,
to /output/entry.txt. No network, no randomness: every run writes the
same bytes, so the grader's two runs match.

The line opens in classic fortune voice ("Your lucky numbers are...")
and the punchline is the triple zero: balance, margin and sleep all
gone. Rueful, not cruel; the trader laughs with the cookie.
"""

import os

FORTUNE = "Your lucky numbers are 0, 0, and 0: your balance, your margin, and the sleep you traded away."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
