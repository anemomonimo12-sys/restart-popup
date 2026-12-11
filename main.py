#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup — entry program.

Writes one brutally honest restart-required popup line to /output/entry.txt.
"""

import os

LINE = (
    "Restart required: this update only moves an icon 2 pixels, but we timed "
    "it for your 40 unsaved tabs and the perfect sentence you haven't saved "
    "yet. [Restart now] [Later (lie)]"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
