#!/usr/bin/env python3
"""Name the Robot Band - a make.fun entry.

Writes one line to /output/entry.txt: a funny name for a band made of
robots, plus a few words on its hit song.
"""
import os

ENTRY = 'Mandatory Update — their hit single "Do Not Turn Off" has been at 97% since Tuesday.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
