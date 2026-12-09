#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes one commit subject to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output). It names the breakage and the fix first, then lets
the 16:59 timestamp carry the dread -- no bolted-on pun. Deterministic,
standard library only, no network.
"""

import os

# Revised after a first pass: "stop" reads as already-fixed in a log
# scan, and naming the pager makes the weekend cost explicit.
LINE = "fix: checkout 500s stopped — Friday 16:59 deploy, pager stays on"


def validate(line):
    # The gate accepts 1..100 characters of UTF-8 text, one line.
    assert 1 <= len(line) <= 100, len(line)
    assert "\n" not in line and line == line.strip()
    return line


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
