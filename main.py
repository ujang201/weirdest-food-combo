"""Defend Your Weirdest Food Combo in One Line.

Writes the single defense line to <output_dir>/entry.txt (output dir
from the MAKEFUN_OUTPUT_DIR env var, default /output). Stdlib only, no
network, deterministic: the same bytes on every run.
"""

import os
import sys

ENTRY = (
    "Anchovies and honey on hot buttered toast: the salt shouts, the "
    "honey melts in to soothe it, and the crunch calls a truce \u2014 "
    "it tastes like the sea learned manners."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> int:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
