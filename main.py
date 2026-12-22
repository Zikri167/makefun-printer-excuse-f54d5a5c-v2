#!/usr/bin/env python3
"""Write the one-line printer excuse to /output/entry.txt."""

import os

# Cartridge politics in one line: a veto, a recount demand, a faked level,
# a failed quorum, and a first-person legal jam.
ENTRY = "Page 3 of your visa form: black vetoed page 4, cyan demanded a recount, magenta faked its level at 12% since June. Quorum failed. I was legally jammed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
