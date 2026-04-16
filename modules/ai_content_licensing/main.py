"""AI content licensing module entry point.

Generates images in bulk from prompt templates via Replicate or fal.ai, then
uploads each result to Adobe Stock and Shutterstock contributor APIs, tagging
them as AI-generated.
"""

from __future__ import annotations

from shared.logger import get_logger
from shared.metrics import record_metric
from shared.notifier import notify

from .config import settings

log = get_logger("ai_content_licensing")


def _generate_image(prompt: str) -> bytes:
    # Placeholder: call Replicate or fal.ai depending on settings.provider.
    log.info("generate_image", extra={"provider": settings.provider, "prompt": prompt})
    return b""


def _upload_adobe_stock(image: bytes, title: str, tags: list[str]) -> str:
    log.info("adobe_stock_upload", extra={"title": title})
    return f"adobe://{title.replace(' ', '-')}"


def _upload_shutterstock(image: bytes, title: str, tags: list[str]) -> str:
    log.info("shutterstock_upload", extra={"title": title})
    return f"shutterstock://{title.replace(' ', '-')}"


def run() -> None:
    log.info("ai_content_licensing_run_start")
    try:
        for template in settings.prompt_templates:
            for variant in settings.variants:
                prompt = template.format(variant=variant)
                image = _generate_image(prompt)
                tags = ["ai-generated", *variant.split()]
                title = prompt[:60]
                adobe_id = _upload_adobe_stock(image, title, tags)
                shutter_id = _upload_shutterstock(image, title, tags)
                record_metric(
                    module="ai_content_licensing",
                    name="asset_uploaded",
                    value=1,
                    tags={
                        "adobe_id": adobe_id,
                        "shutterstock_id": shutter_id,
                        "variant": variant,
                    },
                )
    except Exception as exc:
        log.exception("ai_content_licensing_error")
        notify("ai_content_licensing errored", str(exc), priority="high")
        raise
    log.info("ai_content_licensing_run_end")


if __name__ == "__main__":
    run()
