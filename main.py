#!/usr/bin/env python3
"""Bitcoin price forecast entry for make.fun bounty
u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.

Writes one short forecast to /output/entry.txt: a specific Bitcoin
price in US dollars for the close of 6 December 2026 (the day after
entries close on 5 December 2026), plus concrete reasoning.

Deterministic, stdlib only, no network. The forecast is grounded in
the market as of 3 December 2026: Bitcoin crashed from a $58,935 open
to a $50,855 intraday low after the US quantum-encryption warning and
record spot-ETF outflows, and was trading near $51,700-$52,800 late
in the day, with the $52,884 realized price as support.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes Dec 6 at $54,300. Thursday's crash from $58,935 to "
    "$50,855 on the quantum warning and ETF outflows left it "
    "overextended: buyers lifted it back to $53,700 and $52,884 realized "
    "price is support. Rebound toward $55,000, capped by outflows. "
    "Wrong below $50,855."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check the competition gate before writing: 1-280 chars,
    # not only whitespace.
    assert 1 <= len(ENTRY_TEXT) <= 280, "entry text outside 1-280 chars"
    assert ENTRY_TEXT.strip(), "entry text is only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
