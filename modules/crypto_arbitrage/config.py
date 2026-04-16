"""Configuration for the crypto arbitrage module."""

from __future__ import annotations

import os
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    spread_threshold_pct: float = float(os.getenv("CRYPTO_SPREAD_THRESHOLD_PCT", "0.8"))
    trade_size_usd: float = float(os.getenv("CRYPTO_TRADE_SIZE_USD", "250"))
    loop_interval_seconds: int = int(os.getenv("CRYPTO_LOOP_INTERVAL_SECONDS", "300"))
    symbols: tuple[str, ...] = field(
        default_factory=lambda: tuple(
            s.strip()
            for s in os.getenv("CRYPTO_SYMBOLS", "BTC/USDT,ETH/USDT,SOL/USDT").split(",")
            if s.strip()
        )
    )

    def exchange_credentials(self) -> dict[str, dict[str, str]]:
        return {
            "binance": {
                "api_key": os.getenv("BINANCE_API_KEY", ""),
                "api_secret": os.getenv("BINANCE_API_SECRET", ""),
            },
            "kraken": {
                "api_key": os.getenv("KRAKEN_API_KEY", ""),
                "api_secret": os.getenv("KRAKEN_API_SECRET", ""),
            },
            "coinbase": {
                "api_key": os.getenv("COINBASE_API_KEY", ""),
                "api_secret": os.getenv("COINBASE_API_SECRET", ""),
            },
        }


settings = Settings()
