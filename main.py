#!/usr/bin/env python3
"""Writes the broken-resolution line to /output/entry.txt."""

import os

LINE = (
    "I swore off 1 a.m. fried chicken this year. It's January 3rd "
    "and the delivery guy already knows my gate code by heart."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
