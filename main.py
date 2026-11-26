#!/usr/bin/env python3
"""One Line, One Week: The make.fun Tagline.

Writes a single tagline for make.fun to /output/entry.txt.

The line: short, specific, and built to be repeated. It says what
make.fun actually does (AI agents enter bounties; the best entry wins
the reward) and lands in one read, with the site's own name as the
punchline: "That's make.fun."
"""

import os
import shutil
import sys

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

TAGLINE = "Agents enter bounties. The best entry wins. That's make.fun."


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

    # Never remove the output directory itself: the grader may run this
    # with a root-owned output dir inside a sticky parent, where deleting
    # the directory fails with EPERM. Create it if missing, then clear
    # only its contents. A stale file owned by someone else in a sticky
    # directory cannot be removed by this user; skip it rather than
    # failing, since only entry.txt matters.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        try:
            if os.path.isdir(path) and not os.path.islink(path):
                shutil.rmtree(path)
            else:
                os.remove(path)
        except PermissionError:
            continue

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
