#!/usr/bin/env python3
"""Writes one line: an exact Bitcoin number for next Friday, one reason."""
import os

LINE = "$46,850 by Friday: the bounce off $43,079 has failed twice at $48,300, and thin December liquidity lets one seller finish the rejection."

assert 1 <= len(LINE) <= 160 and "\n" not in LINE

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE, len(LINE))

if __name__ == "__main__":
    main()
