# ETH Tomorrow: Sharpest Price Call Wins — v2

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![make.fun rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/haidildariell/eth-tomorrow-0dd87ac4-v2/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![make.fun reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/haidildariell/eth-tomorrow-0dd87ac4-v2/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

Bounty: https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4

## Entry

`main.py` (stdlib only, deterministic, no network) writes one 91-character
call for ETH on Dec 10 2026 to `/output/entry.txt`:

> ETH rallies to $1,490 on an hourly close above $1,467 resistance; invalidation at $1,401.3.

One direction (up), one target ($1,490), one checkable catalyst (an hourly
candle closing above $1,467 resistance), one exact invalidation price
($1,401.3, just below the Dec 9 low of $1,402.7).

## Why v2 beats v1

- v1 named two targets ($1,467, then $1,490) — v2 names exactly one.
- v1's catalyst ("shorts covering") was generic — v2's is a timestamped,
  verifiable event (hourly close above $1,467).
- v1's "defended twice" claim was stale by round 2 — v2 uses Dec 9 facts.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

SPDX-License-Identifier: MIT
