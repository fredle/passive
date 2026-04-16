# crypto_arbitrage

Cross-exchange spread scanner and executor, built on [CCXT](https://github.com/ccxt/ccxt).

## What it does

- Connects to Binance, Kraken, and Coinbase through CCXT.
- Polls tickers for a configurable set of symbols (default: `BTC/USDT`, `ETH/USDT`, `SOL/USDT`).
- Computes the spread between each pair of exchanges.
- When the spread exceeds `CRYPTO_SPREAD_THRESHOLD_PCT` (net of taker fees),
  logs the candidate and — with real keys and dry-run disabled — executes a
  matched buy/sell of size `CRYPTO_TRADE_SIZE_USD`.
- All candidate and executed trades are written to the `module_metrics` and
  `trade_history` tables.

## Required API keys

| Variable               | Purpose                 |
| ---------------------- | ----------------------- |
| `BINANCE_API_KEY/SECRET`  | Binance trading + ticker data |
| `KRAKEN_API_KEY/SECRET`   | Kraken trading + ticker data  |
| `COINBASE_API_KEY/SECRET` | Coinbase trading + ticker data |
| `COINGECKO_API_KEY`       | Optional reference pricing     |

## Supervision cadence

Every **2–4 hours**. The supervisor reviews spread hit rates, fee assumptions,
and trade PnL, and may recommend threshold/symbol changes.

## Run locally

```bash
python -m modules.crypto_arbitrage.main
```

Or as a container:

```bash
docker compose up crypto_arbitrage
```
