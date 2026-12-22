#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes one line to entry.txt in the output directory. The tree has
done its job since December 1st: one glass bird held perfectly
still, four hundred lights blinked through, a star kept upright.
Then Christmas morning arrives at six, a toddler treats the lowest
branches as a ladder to the cookie plate, and the family looks at
the leaning, needle-shedding tree and decides the tree is the mess.
The complaint is specific because the tree kept receipts: the bird,
the lights, the hour, the climb. It never asked to be furniture
with a star on its head. One line, because a tired tree does not
make speeches; it makes one point and drops a needle for emphasis.
"""
import os
from pathlib import Path

LINE = (
    "I've held Grandma's glass bird since December 1st, blinked "
    "through 400 lights all night, and at 6 a.m. your toddler "
    "climbed me for the cookies — somehow I'm the one who "
    "'looks a mess.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
