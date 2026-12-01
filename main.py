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
    # Competition gate: the pitch must be a single non-blank line of at most
    # 140 characters (the trailing newline is not part of the pitch).
    if not PITCH or not PITCH.strip():
        raise ValueError("pitch must not be blank")
    if "\n" in PITCH or "\r" in PITCH:
        raise ValueError("pitch must be a single line")
    if len(PITCH) > 140:
        raise ValueError(
            f"pitch is {len(PITCH)} characters, over the 140-character limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
