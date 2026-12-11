#!/usr/bin/env python3
"""Entry for 'Restart Required to Update: The Honest One-Line Popup' (make.fun).

Writes one brutally honest restart-popup line to /output/entry.txt.
Pure Python 3.13 standard library only; no network, no input files.
"""

import os

LINE = (
    "Restart required to install updates. Your 40 unsaved tabs, the half-written "
    "invoice, and the 2:47 a.m. breakthrough will not survive — but the update "
    "absolutely will. [Restart now] [Mourn later]"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
