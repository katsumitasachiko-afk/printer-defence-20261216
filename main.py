#!/usr/bin/env python3
"""The Printer's Defence — writes the printer's one-line excuse to entry.txt.

Stdlib only. Deterministic. The output directory comes from MAKEFUN_OUTPUT_DIR
(default /output) and is created if missing.
"""

import os

ENTRY = (
    "I jammed on purpose: that was my one-millionth page and nobody baked a "
    "cake. Now the big 9:15 launch slips, Diane presents from memory, and my "
    "sheet-cake invoice is on her chair."
)

FILENAME = "entry.txt"


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, FILENAME)


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    payload = (ENTRY + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    print("wrote %s (%d bytes incl trailing newline)" % (path, len(payload)))


if __name__ == "__main__":
    main()
