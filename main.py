#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
/output/entry.txt. Deterministic, no network, no randomness, no clock.
"""

import os

LINE = (
    "In 2027, a single AI model will mint, price, and sell one million "
    "NFTs in one day \u2014 and every buyer will be another AI agent, "
    "not a person."
)


def main() -> None:
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 character gate")
    if "\n" in LINE:
        raise SystemExit("entry line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
