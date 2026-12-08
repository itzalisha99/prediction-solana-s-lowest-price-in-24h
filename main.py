#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD plus a short reason.

Live prices checked 2026-12-08 ~14:51 UTC via the Binance data API
(api.binance.com is geo-blocked from this machine; data-api.binance.vision
answers): SOL $59.32, 24h range $58.68-$62.23, -2.24% in 24h; BTC $46,925,
24h range $46,293.68-$48,266.67, +0.94%. SOL's 1h candles fell from $61.34
to ~$59.33 over the day, broke below $60, and tested the $58.68 low twice
(the last hour pushed to $58.82). BTC is stable, so no crash — but the
downtrend is intact and the support is being re-tested a third time. The
call: $58.68 breaks and the low prints at $58.20.
"""

import os

LINE = "SOL bottoms at $58.20 in the next 24h \u2014 it breaks the twice-tested $58.68 low after losing $60, with the last hour already pushing to $58.82."


def verify_written():
    """Read the entry back and check it against the gate: UTF-8 text of
    1-180 characters, not only white space, exactly the line we meant."""
    path = os.path.join("/output", "entry.txt")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    assert text == LINE + "\n", "entry.txt does not match the predicted line"
    assert 1 <= len(text) <= 180, "entry.txt outside the 1-180 char gate"
    assert text.strip(), "entry.txt is only white space"


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    verify_written()


if __name__ == "__main__":
    main()
