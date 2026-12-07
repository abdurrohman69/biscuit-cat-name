#!/usr/bin/env python3
"""Write the one-line cat-name entry to /output/entry.txt."""

import os

LINE = "Biscuit, because she kneads the sofa every night like she's proving dough for a loaf she'll never bake."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
