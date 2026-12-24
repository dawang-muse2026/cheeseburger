#!/usr/bin/env python3
"""One-line cheeseburger recipe for the make.fun bounty.

The program holds a single recipe line for a McDonald's-style
cheeseburger, checks it against the competition gates, then writes
it to /output/entry.txt and prints it. Standard library only, and
the output is the same on every run.
"""

import os
import sys

ENTRY = "Hot patty, melted cheese, cold pickles, warm bun — three temperatures, one bite, zero leftovers."

# The line is 96 characters: a hot patty, melted cheese, cold pickles
# and a warm bun, with the three temperatures as the hook and a
# "zero leftovers" payoff at the end.

MAX_LENGTH = 160


def check_entry(line):
    """Fail loudly if the line breaks any competition gate."""
    if not line:
        sys.exit("error: entry must not be empty")
    if line != line.strip():
        sys.exit("error: entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        sys.exit("error: entry must be a single line")
    if len(line) > MAX_LENGTH:
        sys.exit(
            f"error: entry must be at most {MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    # The judge's first criterion: the line must name at least a bun,
    # a patty and cheese, or anything off that subject loses to any
    # recipe on the subject. Check it here so a bad line fails fast
    # instead of reaching the judge.
    for word in ("bun", "patty", "cheese"):
        if word not in line.lower():
            sys.exit(f"error: entry must name a {word}")


def main():
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
