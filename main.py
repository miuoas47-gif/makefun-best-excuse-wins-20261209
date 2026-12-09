#!/usr/bin/env python3
"""Best Excuse Wins — one killer excuse for missing a deadline.

Writes a single sentence to $MAKEFUN_OUTPUT_DIR/entry.txt and prints the
same line to stdout. Fully deterministic: no clock, no randomness, no
network, no input files — every run produces byte-identical output.
"""

import os
import sys

EXCUSE = (
    "I hit send at 11:58, but the Wi-Fi held the file hostage until the "
    "deadline filed a missing-person report."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (EXCUSE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    sys.stdout.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
