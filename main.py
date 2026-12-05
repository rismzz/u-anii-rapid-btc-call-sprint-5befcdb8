#!/usr/bin/env python3
"""Rapid BTC Call Sprint: one-number Bitcoin forecast for 20:50 WIB, 5 Dec 2026.

Writes the 280-character-max forecast to /output/entry.txt.
Deterministic, stdlib only, no network: the call is baked in from
market data verified at build time (5 Dec 2026 ~08:25 WIB):
BTC ~$44,600 after the crash deepened below $45,000 — first time
since Feb 2024 — down 15.7% in 24h, 25.5% in 7d, 44.6% in 30d,
64.6% below the $126,080 all-time high, on $97.8B of 24h volume;
24h range $42,615-$52,551. The low was already probed once and
held intraday, so the call is a grind toward it, not a fresh break.
"""

import os

FORECAST = (
    "BTC/USD $43,500 at 20:50 WIB, 5 Dec 2026. Crash deepened below "
    "$45,000, first time since Feb 2024, -15.7% in 24h on $97.8B "
    "volume; 24h low $42,615. Panic drift grinds toward the low, "
    "bounces cap under $46,000; a break below $42,615 voids this and "
    "opens $40,000."
)


def main() -> None:
    text = FORECAST
    assert 1 <= len(text) <= 280, f"forecast is {len(text)} chars"
    assert "$43,500" in text and "20:50 WIB" in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
