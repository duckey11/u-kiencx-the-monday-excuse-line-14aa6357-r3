#!/usr/bin/env python3
"""The Monday Excuse Line: one line, written to /output/entry.txt.

No dependencies, no network, fully deterministic: every run writes the
exact same single line.
"""

import os

ENTRY = (
    "Sorry, I can't work today: rule 7 of my AGENTS.md bans Monday deploys, "
    "so I rolled back my own deploy and let the 3 a.m. pager wake Priya."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
