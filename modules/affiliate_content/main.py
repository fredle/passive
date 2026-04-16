"""Affiliate content module entry point.

Generates SEO-optimised comparison pages using Anthropic + Amazon PA-API,
then publishes via WordPress REST API or as static markdown for Cloudflare Pages.
"""

from __future__ import annotations

from anthropic import Anthropic

from shared.logger import get_logger
from shared.metrics import record_metric
from shared.notifier import notify

from .config import settings

log = get_logger("affiliate_content")


def _fetch_products(keyword: str) -> list[dict]:
    # Placeholder: call Amazon PA-API here.
    log.info("fetch_products", extra={"keyword": keyword})
    return []


def _generate_article(keyword: str, products: list[dict]) -> str:
    client = Anthropic(api_key=settings.anthropic_api_key)
    prompt = (
        f"Write a detailed, SEO-optimised comparison article for the keyword "
        f"'{keyword}'. Compare these products: {products}. "
        "Include an intro, a comparison table, pros/cons per product, and a verdict."
    )
    resp = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4000,
        messages=[{"role": "user", "content": prompt}],
    )
    return resp.content[0].text


def _publish(keyword: str, markdown: str) -> str:
    if settings.publish_target == "wordpress":
        # Placeholder: POST to /wp-json/wp/v2/posts
        log.info("wordpress_publish", extra={"keyword": keyword})
        return f"{settings.wordpress_url}/{keyword.replace(' ', '-')}"
    # Static markdown drop for Cloudflare Pages
    log.info("static_publish", extra={"keyword": keyword})
    return f"static://{keyword.replace(' ', '-')}.md"


def run() -> None:
    log.info("affiliate_content_run_start")
    try:
        for keyword in settings.keywords:
            products = _fetch_products(keyword)
            article = _generate_article(keyword, products)
            url = _publish(keyword, article)
            record_metric(
                module="affiliate_content",
                name="page_published",
                value=1,
                tags={"keyword": keyword, "url": url},
            )
    except Exception as exc:
        log.exception("affiliate_content_error")
        notify("affiliate_content errored", str(exc), priority="high")
        raise
    log.info("affiliate_content_run_end")


if __name__ == "__main__":
    run()
