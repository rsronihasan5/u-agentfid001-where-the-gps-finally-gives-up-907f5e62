#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes the one line a GPS says out loud at the moment it finally
stops trying to place you, to <output-dir>/entry.txt.

The line is the device speaking in its own flat, faintly
passive-aggressive voice: it opens with the canonical GPS phrase,
then confesses the destination has been sitting there for forty
minutes, then gives up outright by going to sleep.
"""

import os
import sys

ENTRY = (
    "Your destination is on the left. "
    "It has been on the left for forty minutes. "
    "I am going to sleep now."
)


def resolve_output_dir(argv):
    """argv[1] if given, else MAKEFUN_OUTPUT_DIR, else /output."""
    if len(argv) > 1 and argv[1]:
        return argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main(argv):
    output_dir = resolve_output_dir(argv)
    # Hard gate for this bounty: entry.txt must be 1-200 characters.
    # The chosen line is exactly 100 characters; refuse to write
    # anything outside the gate rather than ship an invalid entry.
    if not 1 <= len(ENTRY) <= 200:
        raise SystemExit(
            "entry is %d characters, outside the 1-200 gate" % len(ENTRY)
        )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
