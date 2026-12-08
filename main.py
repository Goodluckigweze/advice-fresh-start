#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes one sentence of advice for someone starting over to
/output/entry.txt and prints it. Stdlib only: the grader runs pinned
stock python:3.13 with no network.
"""

import os

ENTRY = (
    "Pack one bag today: photos that make you laugh, the book with your notes, "
    "nothing you have to explain."
)


def main() -> None:
    # Guard the sponsor's gate: one line, 1-120 characters, pure ASCII.
    encoded = ENTRY.encode("ascii")
    if not 1 <= len(encoded) <= 120:
        raise ValueError(f"entry line is {len(encoded)} bytes, must be 1-120")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
