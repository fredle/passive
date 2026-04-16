"""Crypto arbitrage module entry point.

Scans configured exchanges for cross-exchange price spreads and executes
trades when the spread exceeds the configured threshold after fees.
"""

from __future__ import annotations

import time
from typing import Iterable

import ccxt

from shared.logger import get_logger
from shared.metrics import record_metric
from shared.notifier import notify

from .config import settings

log = get_logger("crypto_arbitrage")


def _load_exchanges() -> dict[str, ccxt.Exchange]:
    exchanges: dict[str, ccxt.Exchange] = {}
    for name, creds in settings.exchange_credentials().items():
        klass = getattr(ccxt, name)
        exchanges[name] = klass({
            "apiKey": creds["api_key"],
            "secret": creds["api_secret"],
            "enableRateLimit": True,
        })
    return exchanges


def _fetch_tickers(exchanges: dict[str, ccxt.Exchange], symbol: str):
    tickers = {}
    for name, ex in exchanges.items():
        try:
            tickers[name] = ex.fetch_ticker(symbol)
        except Exception as exc:
            log.warning("ticker_fetch_failed", extra={"exchange": name, "error": str(exc)})
    return tickers


def _find_spreads(tickers: dict) -> Iterable[tuple[str, str, float]]:
    names = list(tickers.keys())
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            bid_a = tickers[a].get("bid")
            ask_b = tickers[b].get("ask")
            if not bid_a or not ask_b:
                continue
            spread_pct = ((bid_a - ask_b) / ask_b) * 100
            if abs(spread_pct) >= settings.spread_threshold_pct:
                yield (a, b, spread_pct)


def _execute_trade(buy_ex: str, sell_ex: str, symbol: str, spread: float) -> None:
    log.info("trade_candidate", extra={"buy": buy_ex, "sell": sell_ex, "spread_pct": spread})
    # Placeholder: real execution wiring goes here, guarded by dry-run flag.
    record_metric(
        module="crypto_arbitrage",
        name="trade_candidate",
        value=spread,
        tags={"symbol": symbol, "buy": buy_ex, "sell": sell_ex},
    )


def run() -> None:
    log.info("crypto_arbitrage_run_start")
    try:
        exchanges = _load_exchanges()
        for symbol in settings.symbols:
            tickers = _fetch_tickers(exchanges, symbol)
            for buy_ex, sell_ex, spread in _find_spreads(tickers):
                _execute_trade(buy_ex, sell_ex, symbol, spread)
    except Exception as exc:
        log.exception("crypto_arbitrage_error")
        notify("crypto_arbitrage errored", str(exc), priority="high")
        raise
    log.info("crypto_arbitrage_run_end")


if __name__ == "__main__":
    while True:
        run()
        time.sleep(settings.loop_interval_seconds)
