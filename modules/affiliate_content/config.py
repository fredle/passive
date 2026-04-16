"""Configuration for the affiliate content module."""

from __future__ import annotations

import os
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    anthropic_api_key: str = os.getenv("ANTHROPIC_API_KEY", "")
    amazon_access_key: str = os.getenv("AMAZON_PAAPI_ACCESS_KEY", "")
    amazon_secret_key: str = os.getenv("AMAZON_PAAPI_SECRET_KEY", "")
    amazon_partner_tag: str = os.getenv("AMAZON_PAAPI_PARTNER_TAG", "")
    wordpress_url: str = os.getenv("WORDPRESS_URL", "")
    wordpress_username: str = os.getenv("WORDPRESS_USERNAME", "")
    wordpress_app_password: str = os.getenv("WORDPRESS_APP_PASSWORD", "")
    publish_target: str = os.getenv("AFFILIATE_PUBLISH_TARGET", "wordpress")
    keywords: tuple[str, ...] = field(
        default_factory=lambda: tuple(
            k.strip()
            for k in os.getenv(
                "AFFILIATE_KEYWORDS",
                "best standing desk,best mechanical keyboard,best ultrawide monitor",
            ).split(",")
            if k.strip()
        )
    )


settings = Settings()
