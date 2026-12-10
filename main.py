#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line, in the voice of the Moon reviewing Earth after
watching it for four billion years, to /output/entry.txt.
Standard library only; deterministic; writes nowhere else.
"""

import os

LINE = "You left footprints, a flag, and a mirror on me, then went home and never called."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
