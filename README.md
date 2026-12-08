[![Competition](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/mattchen1029/solana-research-formula-20261208/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/mattchen1029/solana-research-formula-20261208/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

# The Daily Solana Research Formula

Entry for [The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f) on make.fun.

A practical AI workflow formula that automates daily Solana market research and alerting: it names the data it reads (price feeds, on-chain activity, sentiment, model outputs), sets the order its daily checks run in, says which signals separate noise from something worth acting on, and shows how alerts are raised, routed, and kept from repeating themselves.

## Run

```sh
python3 main.py
```

Writes the formula (598 characters) to `/output/entry.txt`. Pure stdlib, no network, deterministic.

Options: `--output PATH` writes to a custom path instead, and `--print` prints the formula to stdout without writing a file. Before writing, the program validates the formula: it must be non-blank, within the 1–600 character gate, and contain all six stage keywords (SOLANA, INGEST, SCORE, DECIDE, ALERT, OPS), failing loudly otherwise.
