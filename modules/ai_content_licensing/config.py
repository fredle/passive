"""Configuration for the AI content licensing module."""

from __future__ import annotations

import os
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    provider: str = os.getenv("AI_IMAGE_PROVIDER", "replicate")
    replicate_token: str = os.getenv("REPLICATE_API_TOKEN", "")
    fal_key: str = os.getenv("FAL_KEY", "")
    stability_api_key: str = os.getenv("STABILITY_API_KEY", "")
    adobe_api_key: str = os.getenv("ADOBE_STOCK_API_KEY", "")
    adobe_contributor_id: str = os.getenv("ADOBE_STOCK_CONTRIBUTOR_ID", "")
    shutterstock_token: str = os.getenv("SHUTTERSTOCK_API_TOKEN", "")
    shutterstock_contributor_id: str = os.getenv("SHUTTERSTOCK_CONTRIBUTOR_ID", "")
    prompt_templates: tuple[str, ...] = field(
        default_factory=lambda: (
            "A cinematic photo of {variant}, 35mm film, shallow depth of field",
            "A minimalist vector illustration of {variant}, flat colours, pastel",
            "A top-down flat-lay of {variant}, studio lighting",
        )
    )
    variants: tuple[str, ...] = field(
        default_factory=lambda: tuple(
            v.strip()
            for v in os.getenv(
                "AI_IMAGE_VARIANTS",
                "a home office desk,a hiking trail at sunrise,a coffee cup on linen",
            ).split(",")
            if v.strip()
        )
    )


settings = Settings()
