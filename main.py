#!/usr/bin/env python3
"""Write the make.fun entry for rejected-olympic-sports to entry.txt.

Deterministic, standard library only, no network. Writes exactly one line
with no trailing newline to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Refuses a blank, multi-line, or over-long entry.
"""

import os
import sys

ENTRY = (
    "Synchronised queue-jumping: athletes race to the till "
    "while pretending they were always there."
)

LIMIT = 200


def main():
    entry = ENTRY
    if not entry:
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(entry) > LIMIT:
        print("entry exceeds %d characters" % LIMIT, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
