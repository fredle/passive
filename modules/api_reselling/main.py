"""API reselling module entry point.

Thin metered wrapper around configurable upstream APIs. Handles per-key quota,
validation, and billing metadata. Designed to run as a Vercel/Railway
serverless function, but also works as a long-running Python service.
"""

from __future__ import annotations

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

import httpx

from shared.logger import get_logger
from shared.metrics import record_metric
from shared.notifier import notify

from .config import settings

log = get_logger("api_reselling")


def _validate_key(api_key: str) -> bool:
    return bool(api_key) and api_key in settings.valid_api_keys


def _meter(api_key: str, endpoint: str, cost: int) -> None:
    record_metric(
        module="api_reselling",
        name="request",
        value=cost,
        tags={"api_key": api_key, "endpoint": endpoint},
    )


def proxy(endpoint: str, payload: dict, api_key: str) -> dict:
    if not _validate_key(api_key):
        return {"error": "invalid_api_key"}
    upstream_url = settings.upstream_for(endpoint)
    if not upstream_url:
        return {"error": "unknown_endpoint"}
    resp = httpx.post(upstream_url, json=payload, timeout=30.0)
    _meter(api_key, endpoint, cost=1)
    return resp.json()


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):  # noqa: N802 (stdlib naming)
        length = int(self.headers.get("content-length", 0))
        body = json.loads(self.rfile.read(length) or b"{}")
        api_key = self.headers.get("x-api-key", "")
        endpoint = self.path.lstrip("/")
        result = proxy(endpoint, body, api_key)
        self.send_response(200 if "error" not in result else 400)
        self.send_header("content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(result).encode())


def run() -> None:
    log.info("api_reselling_run_start", extra={"port": settings.port})
    try:
        HTTPServer(("0.0.0.0", settings.port), Handler).serve_forever()
    except Exception as exc:
        log.exception("api_reselling_error")
        notify("api_reselling errored", str(exc), priority="high")
        raise


if __name__ == "__main__":
    run()
