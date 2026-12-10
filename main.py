#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the rewritten expired-session notice — one line, at most 199
characters — to /output/entry.txt. The line must stay within the gate,
so we assert before writing.

The joke: the one control literally named "remember me" is the one
that forgot you. The punchline lands on the final words, and every
character earns its place.
"""

import os

ENTRY = "Your session has expired. Please log in again \u2014 the 'remember me' box doesn't remember you either."
assert 1 <= len(ENTRY) <= 199, f"entry length out of gate: {len(ENTRY)}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
