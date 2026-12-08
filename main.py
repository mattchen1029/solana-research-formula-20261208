#!/usr/bin/env python3
"""Solana Daily Research Formula — entry writer.

Writes the daily Solana market-research workflow formula to
/output/entry.txt. Pure stdlib, no network, deterministic output.
The formula text is the entry itself; it is embedded here so the
graded artifact is exactly what this program produces.
"""

import argparse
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


# Required keywords: every daily-loop stage must appear in the formula,
# otherwise the graded text would be missing a step of the workflow.
REQUIRED_KEYWORDS = ("SOLANA", "INGEST", "SCORE", "DECIDE", "ALERT", "OPS")


def validate(text: str) -> None:
    """Fail loudly if the formula breaks the entry gate or is incomplete."""
    if not text.strip():
        raise ValueError("entry is blank")
    if not (1 <= len(text) <= 600):
        raise ValueError(f"entry length {len(text)} outside 1-600 gate")
    missing = [kw for kw in REQUIRED_KEYWORDS if kw not in text]
    if missing:
        raise ValueError(f"formula missing required keyword(s): {', '.join(missing)}")


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the daily Solana research formula to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="output file path (default: $OUTPUT_DIR/entry.txt, "
        "or /output/entry.txt when OUTPUT_DIR is unset)",
    )
    parser.add_argument(
        "--print",
        dest="print_only",
        action="store_true",
        help="print the formula to stdout instead of writing a file",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    text = ENTRY_TEXT
    try:
        validate(text)
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1
    if args.print_only:
        print(text, end="")
        return 0
    if args.output:
        path = args.output
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
