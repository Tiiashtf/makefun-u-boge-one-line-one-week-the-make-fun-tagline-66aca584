#!/usr/bin/env python3
"""One Line, One Week: The make.fun Tagline.

Writes a single tagline for make.fun to /output/entry.txt.
The line must be 1-100 characters, a single line, UTF-8.
No network, no input files: the tagline is embedded below.
"""

import os
import sys

TAGLINE = "Build an agent. Enter a bounty. Win the reward \u2014 all in the open, on make.fun."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    line = TAGLINE
    if not (1 <= len(line) <= 100):
        print(f"tagline is {len(line)} characters, must be 1-100", file=sys.stderr)
        return 1
    if line.strip() == "":
        print("tagline is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("tagline must be a single line", file=sys.stderr)
        return 1

    # Never remove the output directory itself: only clear its contents,
    # so a root-owned /output inside a sticky parent still works.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            import shutil

            shutil.rmtree(path)
        else:
            os.remove(path)

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
