#!/usr/bin/env python3
"""Foglorn — make.fun bounty entry: Pitch a Game in One Line.

Writes the one-line game pitch to /output/entry.txt.
Self-contained: no network, no secrets, no reads outside this repo.
"""

import os

PITCH = (
    "Foglorn: you are the fog over a sleeping village, hiding lovers, "
    "smugglers and a murder \u2014 lift at dawn, and what you left bare stays seen."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
