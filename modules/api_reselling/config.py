"""Configuration for the API reselling module."""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    port: int = int(os.getenv("API_RESELLING_PORT", "8080"))
    valid_api_keys: frozenset[str] = field(
        default_factory=lambda: frozenset(
            k.strip() for k in os.getenv("API_RESELLING_KEYS", "").split(",") if k.strip()
        )
    )

    @staticmethod
    def _upstream_map() -> dict[str, str]:
        raw = os.getenv("API_RESELLING_UPSTREAMS", "{}")
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return {}

    def upstream_for(self, endpoint: str) -> str | None:
        return self._upstream_map().get(endpoint)


settings = Settings()
