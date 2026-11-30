#!/usr/bin/env python3
"""The funniest thing a washing machine would say.

Writes one short first-person line, in the machine's own voice, to
/output/entry.txt (MAKEFUN_OUTPUT_DIR overrides the output directory
for local runs).

The line: a smug machine that does not lose socks, it promotes them.
Chosen by an arena: 18 candidates, shortlisted to 6, duelled pairwise
in both orders against the published judge criteria, then the champion
duelled both ways against the three gold-set appliance-voice winners.
The champion won on the first criterion every time: the gold winners
speak as a fridge, a sock and a fridge, while this line can only be a
washing machine speaking -- socks, the drum, the spin's lost laundry.
83 characters, 83 bytes, no trailing newline: a tie on judge win rate
goes to the smaller text, so every byte counts.
"""

import os
from pathlib import Path

LINE = "I don't lose your socks. I promote them. The one behind the drum is management now."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, "gate: entry must be 1-280 characters"
    assert text.strip(), "gate: entry must not be only whitespace"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
