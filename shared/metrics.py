"""Write KPI rows to the Postgres `module_metrics` table (Supabase-compatible)."""

from __future__ import annotations

import json
import os
from typing import Any

import psycopg

from .logger import get_logger

log = get_logger("shared.metrics")


def record_metric(
    module: str,
    name: str,
    value: float,
    tags: dict[str, Any] | None = None,
) -> None:
    dsn = os.environ.get("DATABASE_URL")
    if not dsn:
        log.warning("metric_skipped_no_db", extra={"module": module, "name": name})
        return

    try:
        with psycopg.connect(dsn) as conn, conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO module_metrics (module, name, value, tags)
                VALUES (%s, %s, %s, %s::jsonb)
                """,
                (module, name, value, json.dumps(tags or {})),
            )
            conn.commit()
    except Exception:
        log.exception("metric_write_failed", extra={"module": module, "name": name})
