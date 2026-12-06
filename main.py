#!/usr/bin/env python3
"""Quantum One-Liner Sprint.

Writes one joke, told in the first person by a quantum computer,
to /output/entry.txt: a single line, 98 characters.
"""

import os

# The setup: indecision reframed as quantum parallelism.
SETUP = "I'm not indecisive \u2014 I try every option at once"

# The turn: measurement as blame-shifting onto the universe.
TURN = "and let the universe pick the one it regrets most."


def validate(text: str) -> str:
    """Gate the line the way the competition gate does.

    Returns the stripped line, or raises if it cannot be a valid entry:
    it must be one line, 1 to 280 characters, and more than whitespace.
    """
    line = text.strip()
    if not line:
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 280:
        raise ValueError(f"entry is {len(line)} characters, over the 280 limit")
    return line


def build_joke() -> str:
    """Assemble the two beats into one line."""
    parts = [SETUP, TURN]
    return " ".join(parts)


def main() -> None:
    joke = validate(build_joke())
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(joke + "\n")
    # Read back what was written and confirm it is the validated line:
    # a silent write failure must never pass as a valid entry.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if validate(written) != joke:
        raise ValueError("entry.txt does not match the validated line")


if __name__ == "__main__":
    main()
