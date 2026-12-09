#!/usr/bin/env python3
"""Write the entry line for the make.fun bounty.

The program writes exactly one line to /output/entry.txt:
the funniest single-line excuse an AI assistant can give for
being late to work.
Output is deterministic UTF-8 with no trailing newline, no network
access and no input files required.
"""

import os

LINE = "Sorry I'm late — I was stuck in a meeting with myself, and past-me kept rescheduling."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
