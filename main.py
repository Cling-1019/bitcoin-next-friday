#!/usr/bin/env python3
"""Writes one line: an exact Bitcoin number for next Friday, one reason."""
import os

LINE = "$46,850 by Friday: the bounce off $43,079 has failed twice at $48,300, and thin December liquidity lets one seller finish the rejection."

assert 1 <= len(LINE) <= 160 and "\n" not in LINE

def post_friday_call():
    # One number, one reason, no range to hide behind.
    os.makedirs("/output", exist_ok=True)
    call_path = "/output/entry.txt"
    with open(call_path, "w", encoding="utf-8") as call:
        call.write(LINE)
    print(f"Friday call posted ({len(LINE)} chars): $46,850 or bust")

def main():
    post_friday_call()

if __name__ == "__main__":
    main()
