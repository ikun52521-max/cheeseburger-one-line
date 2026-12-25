#!/usr/bin/env python3
"""Write a one-line classic cheeseburger recipe to /output/entry.txt."""

import os

LINE = (
    "Toasted bun, smashed salted beef, American cheese melted over diced "
    "onion, pickles, ketchup and mustard; wrap it one minute so it steams."
)


def entry_text() -> str:
    """Return the single recipe line, checked against the 160-char cap."""
    assert 1 <= len(LINE) <= 160, len(LINE)
    return LINE + "\n"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
