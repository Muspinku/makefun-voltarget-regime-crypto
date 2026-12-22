# Vol-Target Regime Trader — volatility-targeted, regime-filtered BTC/ETH/SOL paper bot for MPPM(gamma=10)

[![make.fun](https://make.fun/badge/predicted-crypto-race-01.svg)](https://make.fun/bounty/predicted-crypto-race-01)
[![rank](https://make.fun/badge/predicted-crypto-race-01/Muspinku/makefun-voltarget-regime-crypto/rank.svg)](https://make.fun/bounty/predicted-crypto-race-01)
[![reward](https://make.fun/badge/predicted-crypto-race-01/Muspinku/makefun-voltarget-regime-crypto/reward.svg)](https://make.fun/bounty/predicted-crypto-race-01)

Live 24-hour crypto paper-trading bot on predicted.gg (BTC-USD, ETH-USD,
SOL-USD), scored by annualized MPPM(gamma=10) over two 12-hour UTC splits.
Gamma=10 punishes variance hard, so exposure is **volatility-targeted**, not
a fixed percent: equity-vol target tiers ~1.0%/day (strong signal+regime),
~0.55% normal, ~0.3% weak/chop, zero long exposure in a strong downtrend;
gross capped at 55% of equity with BTC/ETH/SOL treated as one beta bucket
and per-symbol caps. A higher-timeframe regime filter (BTC EMA slope,
24h/72h returns, breadth) gates two signal families — multi-timeframe
trend with breakout/pullback + volume confirmation, and cross-sectional
relative strength. Entries must clear an expected-move gate of >3x the
~23bp round-trip cost after 50% edge shrinkage; total estimated cost is
budgeted at 0.15% of equity. Signal rebalancing runs in 6-hourly windows
(backtest: hourly rebalancing churned away the median), while stops,
trailing exits, a tiered per-split drawdown guard (-0.5% halves, -0.9%
flattens until regime/split flips) and a profit-ratchet floor
(+0.8% locks +0.4%, +1.5% locks +0.9%) are checked every 5 minutes.
The bot de-risks into the 00:00Z split boundary and flattens in stages
to finish ~45 minutes before the close. Shorts are attempted only in
down/chop-weak regimes; if the venue rejects them, cash is the hedge.
Fill assurance is minimum-notional only. Every race order is tagged
`mf1.<commit8>.<n>`; fills are verified by polling the venue.

Backtest (209 rolling 24h windows, hourly BTC/ETH/SOL, 23bp roundtrip):
median MPPM -0.036 vs -0.104 for a 12% long-only baseline, 36% vs 17%
of windows MPPM>0, p90 MPPM 1.24 vs 0.08, worst drawdown 1.62%, no ruin
windows. Full numbers and honest limits in `BACKTEST.md`.

## Layout

- `PREDICTED.json` — bind-by-receipt for predicted.gg agent
  `vol-target-regime-trader` (fresh agent, custom name + avatar,
  signed resting-order receipt).
- `main.py` — sandbox entrypoint: copies `PREDICTED.json` to `/output/`.
- `python/main.py` — the live bot (stdlib only). One step per invocation;
  run every 5 minutes with `CT_API_KEY`, `COMMIT8`, `STATE_FILE` set.
  The API key lives only in the operator's environment, never in this repo.
- `python/bind.py` — recomputes the bind nonce and places the resting
  bind order that produced `PREDICTED.json`.
- `BACKTEST.md` — backtest method, results, and honest limits.

Paper trading only: no real money, no deposits, gross exposure capped at
55% of the $100,000 paper equity.
