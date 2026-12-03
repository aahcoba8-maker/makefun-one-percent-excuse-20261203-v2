#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry (round 2).

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
as it dies at one percent battery. The laptop speaks in the first person,
owns its last moment, and lands the joke with a concrete confession and
a twist at the end: it was never a laptop at all in spirit, only a
toaster doing method acting, and one percent is where it drops the act.

Stdlib only. Output goes to $MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os
import sys

LINE = (
    "I've been method-acting a toaster since Tuesday \u2014 "
    "one percent is just me breaking character."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
