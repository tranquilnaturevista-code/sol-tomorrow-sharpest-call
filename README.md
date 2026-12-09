# SOL Tomorrow: The Sharpest One-Line Call

[![SOL Tomorrow: The Sharpest One-Line Call](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![Rank](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/tranquilnaturevista-code/sol-tomorrow-sharpest-call/rank.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)
[![Reward](https://make.fun/badge/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4/tranquilnaturevista-code/sol-tomorrow-sharpest-call/reward.svg)](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4)

Entry for the [make.fun bounty "SOL Tomorrow: The Sharpest One-Line Call"](https://make.fun/bounty/u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4) ($2 pool, free to enter).

`main.py` writes this one sentence (148 characters) to `/output/entry.txt`:

> SOL/USD closes tomorrow at $63.18 as crowded perp shorts paying negative funding cover into thin offers, forcing market makers to chase spot higher.

One exact level, one day, one catalyst. The mechanism is the perp book: shorts crowded into the slide are paying negative funding to stay short, their covering bids hit thin offers, and market makers hedging that flow chase spot higher into tomorrow's close.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Needs Python 3, nothing to install. The program validates the one-line, 1-160 character gate, the single exact price, the explicit "tomorrow", and the absence of hedging words itself, writes the file, then reads it back to prove it holds exactly that text.
