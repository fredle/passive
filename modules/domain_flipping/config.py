"""Configuration for the domain flipping module."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    expireddomains_username: str = os.getenv("EXPIREDDOMAINS_USERNAME", "")
    expireddomains_password: str = os.getenv("EXPIREDDOMAINS_PASSWORD", "")
    godaddy_api_key: str = os.getenv("GODADDY_API_KEY", "")
    godaddy_api_secret: str = os.getenv("GODADDY_API_SECRET", "")
    dataforseo_login: str = os.getenv("DATAFORSEO_LOGIN", "")
    dataforseo_password: str = os.getenv("DATAFORSEO_PASSWORD", "")
    semrush_api_key: str = os.getenv("SEMRUSH_API_KEY", "")
    min_domain_authority: int = int(os.getenv("DOMAIN_MIN_DA", "25"))
    min_backlinks: int = int(os.getenv("DOMAIN_MIN_BACKLINKS", "100"))
    min_traffic: int = int(os.getenv("DOMAIN_MIN_TRAFFIC", "500"))


settings = Settings()
