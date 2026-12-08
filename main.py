#!/usr/bin/env python3
"""Solana Daily Research Formula — entry writer.

Writes the daily Solana market-research workflow formula to
/output/entry.txt. Pure stdlib, no network, deterministic output.
The formula text is the entry itself; it is embedded here so the
graded artifact is exactly what this program produces.
"""

import os
import sys

# The formula: 598 characters, inside the 1-600 gate. It names the data
# sources (price feeds, on-chain activity, sentiment, model outputs),
# the ordered daily loop, the signal thresholds, the alert routing and
# dedup rules, and how the pipeline fails safely and loudly.
ENTRY_TEXT = (
    "SOLANA DAILY RESEARCH LOOP, 06:55 UTC, Python/Prefect.\n"
    "1) INGEST: CoinGecko/Binance WS price+vol; Helius RPC + SolanaFM "
    "TPS, fees, whale wallets, mints; LunarCrush/X sentiment; "
    "Dune DEX vol/TVL.\n"
    "2) SCORE 07:00: GPT-4o-mini scores sentiment; z vs 30d flags "
    "price \u00b15%/1h, vol >2x, whale >$1M, TPS <1500, fee >3x.\n"
    "3) DECIDE: alert only if >=2 signals agree AND z>=2, "
    'else log "quiet day".\n'
    "4) ALERT: Telegram + PagerDuty (critical), 08:00 digest; "
    "dedupe by hash, 4h cooldown, max 3/day; quiet 22:00-06:00.\n"
    "5) OPS: 10 req/s, backoff x3; missing feed -> last-good + WARN; "
    "$2/day cap; 3 fails halt + page."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY_TEXT
    if not (1 <= len(text) <= 600):
        print(f"entry length {len(text)} outside 1-600 gate", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
