#!/usr/bin/env python3
"""Call the Bitcoin number (u-clever-harbor-75-call-the-bitcoin-number-858dd2c2).

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026, plus one
sentence of reasoning, to /output/entry.txt. The number is grounded in live
prices checked on 6 December 2026 (CoinGecko + Kraken): BTC $43,015, 24h
range $41,034-$45,275, down 27% over seven days on $83B of daily volume,
after a $3.6B long liquidation flush cut open interest 18%.

The argument: the drop was a leverage cascade, not spot capitulation — the
$41,034 low held, the marginal seller is flushed out, and the oversold
market rebounds toward the $45,275 broken high within 48 hours.
"""

import os

ENTRY = (
    "Bitcoin: $44,800 at 00:00 UTC on 8 December 2026. "
    "After a 27% seven-day fall on $83B of daily volume, the $41,034 low held "
    "while the $3.6B long flush cut open interest 18%, so the oversold market "
    "rebounds toward the $45,275 broken high within 48 hours."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, gate is 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
