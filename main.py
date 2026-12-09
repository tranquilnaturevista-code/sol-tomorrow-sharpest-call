#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one exact SOL/USD price call for tomorrow, with its single
catalyst, to /output/entry.txt (or $OUTPUT_DIR/entry.txt).

The call is one firm sentence with no range and no hedge: crowded
perp shorts paying negative funding are the fuel, their covering
into thin offers is the mechanism, and market makers chasing spot
higher is how that flow reaches the closing price by tomorrow.
Mechanism note: negative funding makes holding the short costly,
so covering is forced flow rather than discretionary buying; with
few resting offers, that forced buying lifts spot quickly.
"""

import os
import re
import sys

ENTRY = (
    "SOL/USD closes tomorrow at $63.18 as crowded perp shorts paying "
    "negative funding cover into thin offers, forcing market makers "
    "to chase spot higher."
)


def main():
    text = ENTRY
    # Gate checks: one line, 1-160 UTF-8 characters, one exact price,
    # the word "tomorrow", and no hedging language.
    if "\n" in text or not 1 <= len(text) <= 160:
        print(
            "gate failure: need one line of 1-160 characters, got %d"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    numbers = re.findall(r"\d+(?:\.\d+)?", text)
    if numbers != ["63.18"]:
        print("gate failure: expected one price number, got %r" % numbers,
              file=sys.stderr)
        sys.exit(1)
    if "tomorrow" not in text.lower():
        print("gate failure: missing the word 'tomorrow'", file=sys.stderr)
        sys.exit(1)
    hedges = re.findall(r"\b(could|might|maybe|perhaps|if)\b", text.lower())
    if hedges:
        print("gate failure: hedging words present: %r" % hedges,
              file=sys.stderr)
        sys.exit(1)
    if not text.endswith(".") or text.count(".") != 2:
        # One sentence: the only periods are the price decimal and
        # the final full stop.
        print("gate failure: not a single clean sentence", file=sys.stderr)
        sys.exit(1)
    out_dir = os.path.abspath(os.environ.get("OUTPUT_DIR", "/output"))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)
    print("Wrote entry.txt: %d characters (%d bytes)"
          % (len(written), len(written.encode("utf-8"))))
    print(written)


if __name__ == "__main__":
    main()
