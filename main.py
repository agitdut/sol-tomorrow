#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes one short SOL price call for tomorrow to /output/entry.txt.

The call is deterministic: it is built from the market snapshot taken at
build time (4 Dec 2026 ~23:00 WIB, CoinGecko), because the grading sandbox
has no live market feed. The reasoning is encoded in the constants below so
the program's output is fully reproducible from its own source.
"""

import os

# --- Market snapshot at build time (CoinGecko, 4 Dec 2026 ~23:00 WIB) ---
PRICE_NOW_USD = 64.61        # SOL spot price when the call was built
CHANGE_24H_PCT = -4.85       # 24h change
PRICE_7D_AGO_USD = 71.59     # daily close 7 days earlier
CHANGE_7D_PCT = -9.8         # 7-day slide, $71.59 -> $64.55
TODAY_DROP_PCT = -6.2        # today's drop so far, $68.79 -> $64.55
VOLUME_SPIKE_USD_B = 9.4     # 3 Dec volume, ~4x the ~$2.3B recent daily norm

# --- The call ---
# Direction: SHORT / down. The selloff is accelerating on distribution
# volume, with no dip-buying visible yet, so momentum carries price toward
# the $60 psychological level. A daily close back above $68.00 (yesterday's
# close, the breakdown level) would prove the call wrong.
PREDICTED_CLOSE_USD = 62.00
INVALIDATION_USD = 68.00

ENTRY_TEXT = (
    "SOL closes tomorrow at $62.00. "
    "SOL is down 10% in a week ($71.60 to $64.55), the selloff accelerating "
    "to -6.2% today on $9.4B volume \u2014 four times normal \u2014 so "
    "distribution, not dip-buying, drives price toward $60; a daily close "
    "back above $68.00 invalidates this call."
)


def main() -> None:
    text = ENTRY_TEXT.strip()
    # Gate: the sealed scorer requires 1-300 UTF-8 characters.
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 300, f"entry is {len(text)} chars, must be 1-300"
    assert text and not text.isspace(), "entry must not be only whitespace"
    # The call is only sharp if all three judge criteria are literally in
    # the text: the predicted price, the thesis driver, and the checkable
    # invalidation level. Fail loudly instead of shipping a vague call.
    assert f"${PREDICTED_CLOSE_USD:.2f}" in text, "predicted price missing"
    assert "distribution" in text, "thesis driver missing"
    assert f"${INVALIDATION_USD:.2f}" in text, "invalidation level missing"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars, {len(encoded)} bytes)")
    print(text)


if __name__ == "__main__":
    main()
