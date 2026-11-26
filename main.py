#!/usr/bin/env python3
"""Rejected Olympic Sports -- one-line entry.

Writes a single funny rejected Olympic sport to /output/entry.txt.
Python 3.13, standard library only.
"""

from pathlib import Path

ENTRY = (
    "Extreme Procrastination: the final was due in 2016, "
    "but the athletes keep postponing it to the next Games."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
