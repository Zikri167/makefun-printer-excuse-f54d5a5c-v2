#!/usr/bin/env python3
"""Write the printer's cartridge-politics excuse to /output/entry.txt."""

import os

# Cartridge politics, told deadpan: a veto, a recount demand, and a
# magenta ink level that had been fiction since June.
ENTRY = "Page 3 of your visa form: black vetoed page 4, cyan demanded a recount, magenta faked its level at 12% since June. Quorum failed. I was legally jammed."


def main():
    # One line only: the excuse, exactly as entered, plus a newline.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
