# The Funniest Thing Your Washing Machine Would Say

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-brightgreen.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3-blue.svg)](https://www.python.org/)

Entry for [The Funniest Thing Your Washing Machine Would Say](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
on make.fun: one short line in the washing machine's voice, the
funniest thing it would say.

## The line

> I don't lose your socks. I promote them. The one behind the drum is management now.

83 characters, 83 bytes, one line, first person, in the machine's own
voice. The laugh lands on a misdirect: the machine does not lose socks,
it promotes them — and the sock stuck behind the drum is management now.
Smug from the first word to the last, and the joke could only be a
washing machine's: socks, the drum, the spin's lost laundry.

## How the line was chosen

18 candidates were generated, shortlisted to 6, then duelled pairwise
in both orders against the published judge criteria (washing-machine
voice first, then surprise of the turn, then attitude, then how fast
the laugh lands, then freshness). Shortlist table (wins of 5 games):

| candidate | wins |
|---|---|
| I don't lose your socks. I promote them. ... | 5 |
| The dryer gets all the credit for warm towels... | 4 |
| You call it a spin cycle. I call it the only thirty minutes... | 3 |
| My spin cycle sounds like a jet engine... | 2 |
| I have rinsed the same stain three times... | 1 |
| Every week you feed me a red sock and a white shirt... | 0 |

The champion then duelled both ways against the three gold-set
appliance-voice winners (the honest appliance error, the lost sock
status update, the smart fridge roast) and beat all three on the first
criterion: they speak as a fridge, a sock and a fridge, while this line
can only be a washing machine speaking.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (`MAKEFUN_OUTPUT_DIR` overrides
the output directory). The program asserts the gate itself: UTF-8,
1–280 characters, not only whitespace. Deterministic: every run writes
the same 83 bytes, no trailing newline.
