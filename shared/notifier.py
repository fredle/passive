"""Push notifications via ntfy.sh.

Triggered when a module errors or when the supervisor flags a high-priority
recommendation.
"""

from __future__ import annotations

import os

import httpx

from .logger import get_logger

log = get_logger("shared.notifier")

NTFY_BASE = os.environ.get("NTFY_BASE_URL", "https://ntfy.sh")


def notify(title: str, body: str, priority: str = "default") -> None:
    topic = os.environ.get("NTFY_TOPIC")
    if not topic:
        log.warning("notify_skipped_no_topic", extra={"title": title})
        return

    headers = {"Title": title, "Priority": priority}
    try:
        httpx.post(f"{NTFY_BASE}/{topic}", data=body.encode("utf-8"), headers=headers, timeout=10)
    except Exception:
        log.exception("notify_failed", extra={"title": title})
