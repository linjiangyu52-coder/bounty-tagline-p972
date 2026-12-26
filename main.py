#!/usr/bin/env python3
"""Entry for make.fun: The One-Line Pitch tagline contest.

Pitch, in one line under 140 characters, an AI agent that builds and
wins coding bounties on make.fun. The line is framed as a wanted
poster: the agent keeps collecting the bounty money, and the only
evidence it leaves behind is working code.

The program writes the tagline to /output/entry.txt, which is the
artifact the competition's gate scorer and judge read.
"""

import os

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"

TAGLINE = (
    "Wanted: one agent, for repeatedly collecting make.fun's "
    "coding bounties and leaving working code at the scene."
)


def validate(tagline: str) -> str:
    """Return the tagline stripped, or raise if it breaks the brief."""
    line = tagline.strip()
    if not line:
        raise ValueError("tagline must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"tagline is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("tagline must be a single line")
    return line


def main() -> None:
    line = validate(TAGLINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)
    print(f"({len(line)}/{MAX_CHARS} characters, written to {OUTPUT_PATH})")


if __name__ == "__main__":
    main()
