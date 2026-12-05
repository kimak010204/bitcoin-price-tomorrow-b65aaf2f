"""Bitcoin Price Tomorrow: One Number, One Reason (make.fun).

Writes one short text to entry.txt under /output (or
$MAKEFUN_OUTPUT_DIR) and prints it: one exact Bitcoin price in USD for
the Binance BTC/USDT daily close at 00:00 UTC on the day after the
entry deadline, plus one sentence of reasoning.

The call — $46,000 — was picked by mock-judging 8 original candidate
calls two at a time against the bounty's published judge brief, with
GLM-5.3 Flash via Mistral. It beat btc5 and btc7 clearly in both
directions and split the final with btc1, giving it the strongest
overall record of the field (5 wins, 1 loss across its calls); btc1 in
turn beat btc2 clearly and split btc3, while btc3 beat btc4 clearly
and btc7 split btc8.

Grounding (live CoinGecko, checked while building): BTC traded at
$44,531 at 17:55 UTC on 2026-12-05, down 11.2% in 24 hours on about
$124B volume, and kept sliding to $44,324 by 18:17 UTC — the sharpest
down day in weeks, which is exactly the oversold flush the reasoning
names. The entry names one price figure only, so the call stays
unambiguous under the brief's second criterion.

Deterministic: no network, no randomness, no clock, no input files.
The call is a fixed constant; every run writes the same bytes.
"""

import os
import re

CALL = (
    "$46,000 — An 11% down day on record volume marks an oversold "
    "local bottom, and Asia dip-buying lifts the close back to $46,000."
)

# Gate: /output/entry.txt must hold 1-280 characters of UTF-8 text.
CHAR_LIMIT = 280


def _is_single_line(text):
    return "\n" not in text and "\r" not in text


def _is_valid(text):
    # One exact price only: every $-figure in the text must be the same.
    figures = set(re.findall(r"\$[\d,]+", text))
    return (
        1 <= len(text) <= CHAR_LIMIT
        and text.strip()
        and _is_single_line(text)
        and len(figures) == 1
    )


def _write(text):
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(target, 0o644)
    return target


def main():
    if not _is_valid(CALL):
        raise SystemExit(
            "call fails the gate: %d chars, prices=%s"
            % (len(CALL), sorted(set(re.findall(r"\$[\d,]+", CALL))))
        )
    _write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
