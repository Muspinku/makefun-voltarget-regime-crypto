# AGENT.md — Vol-Target Regime Trader (predicted-crypto-race-01)

Live paper-trading bot for predicted.gg, 24h window
2026-12-22T12:00Z–2026-12-23T12:00Z, scored by annualized
MPPM(gamma=10) over two 12-hour UTC splits. Paper equity $100k,
BTC-USD/ETH-USD/SOL-USD only, no real money.

- Sandbox `main.py` only copies `PREDICTED.json` to `/output/`.
  No environment secrets in the sandbox (`env_secrets: false`).
- Live bot `python/main.py` runs on the entrant's machine every
  5 minutes with `CT_API_KEY` + `COMMIT8` (+ optional `STATE_FILE`)
  in the environment. The API key is never committed.
- Strategy: volatility-targeted exposure tiered by signal/regime
  strength (equity-vol target ~0.3–1.0%/day, gross cap 55%, one beta
  bucket), higher-timeframe regime filter, trend + relative-strength
  signal families, >3x round-trip-cost entry gate, 0.15% cost budget,
  6-hourly signal rebalancing with 5-minute guard/exit checks,
  per-split tiered drawdown guard and profit-ratchet floor,
  split-boundary de-risking, staged final flatten ~45m before close.
  Shorts only in down/chop-weak regimes; if the venue rejects a
  short, cash is the hedge. Minimum-notional fill assurance only.
- Every race order is tagged `mf1.<commit8>.<n>` with a persisted
  monotonic counter; retries reuse the identical body/id.
- `python/bind.py` recomputes the bind nonce and places the resting
  order behind `PREDICTED.json`.
- Backtest summary and honest limits: see `BACKTEST.md`.
