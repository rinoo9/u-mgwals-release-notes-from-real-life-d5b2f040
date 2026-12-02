#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun bounty entry.

Writes one line to /output/entry.txt: a brutally honest changelog
entry for an everyday habit — a gym membership that keeps renewing
while its member never shows up. Deterministic: the same line
every run.
"""

import os

ENTRY_NAME = "u-mgwals-release-notes-from-real-life-d5b2f040"

CHANGELOG_LINE = (
    "v0.0.1: Gym membership auto-renewed for the 14th month running. "
    "Bug #112: member last seen inside a gym in March 2024."
)

MAX_ENTRY_CHARS = 160


def build_entry() -> str:
    """Return the single changelog line, enforcing the 160-char gate.

    The gate checks /output/entry.txt: UTF-8 text of 1 to 160
    characters, not only white space, and a single line.
    """
    line = CHANGELOG_LINE.strip()
    if not line:
        raise ValueError("entry is empty or only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(line)} chars, outside the 1-{MAX_ENTRY_CHARS} range"
        )
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
