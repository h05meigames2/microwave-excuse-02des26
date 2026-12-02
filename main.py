#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes one original one-line excuse, in the microwave's own voice, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no dependencies, fully deterministic.
"""

import os
import sys

EXCUSE = (
    "The heating element quit thirty seconds in, so I kept spinning "
    "and hoped you'd blame the soup."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
