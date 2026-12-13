#!/usr/bin/env python3
"""Entry program: writes the one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "In my defense, 'hello world' deserved enterprise-grade observability, "
    "feature flags for each letter, and a rollback plan in case the "
    "greeting went to production."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
