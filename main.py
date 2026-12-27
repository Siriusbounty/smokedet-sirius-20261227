#!/usr/bin/env python3
"""The Critic, Silenced - a one-line restaurant review by a kitchen smoke detector."""

import os

ENTRY = "One star: the chicken was cremated, the peas were witnesses, I screamed the review from the ceiling—and the chef silenced the critic by pulling my battery."


def main() -> None:
    """Write the single-line review to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
