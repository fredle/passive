"""Claude-driven module supervisor.

For a given module, loads current KPI metrics from Postgres and the module's
own `main.py` source, sends both to Claude, and persists the response (plus
any proposed revised script) into the `review_queue` table for human approval.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import psycopg
from anthropic import Anthropic

from shared.logger import get_logger
from shared.notifier import notify

log = get_logger("supervisor")

MODULE_ROOT = Path(__file__).resolve().parents[1] / "modules"

SYSTEM_PROMPT = """You are a supervisor for an autonomous income module.
Given the module's source and its recent KPIs, return JSON with keys:
  priority: one of 'low', 'medium', 'high'
  recommendations: a bulleted list of concrete changes
  revised_script: the full revised main.py, or null if no code change is warranted
Only propose a revised_script when the data clearly justifies it.
"""


def _load_metrics(conn: psycopg.Connection, module: str) -> list[dict[str, Any]]:
    with conn.cursor() as cur:
        cur.execute(
            """
            SELECT ts, name, value, tags
            FROM module_metrics
            WHERE module = %s
              AND ts > now() - interval '30 days'
            ORDER BY ts DESC
            LIMIT 500
            """,
            (module,),
        )
        cols = [d.name for d in cur.description]
        return [dict(zip(cols, row)) for row in cur.fetchall()]


def _load_source(module: str) -> str:
    path = MODULE_ROOT / module / "main.py"
    return path.read_text(encoding="utf-8")


def _call_claude(source: str, metrics: list[dict]) -> dict[str, Any]:
    client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    resp = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=8000,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": (
                    "Module source:\n```python\n" + source + "\n```\n\n"
                    "Recent KPIs (JSON):\n" + json.dumps(metrics, default=str)
                ),
            }
        ],
    )
    text = resp.content[0].text
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return {"priority": "low", "recommendations": text, "revised_script": None}


def _write_review(
    conn: psycopg.Connection,
    module: str,
    result: dict[str, Any],
) -> None:
    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO review_queue (module, priority, recommendations, revised_script, status)
            VALUES (%s, %s, %s, %s, 'pending')
            """,
            (
                module,
                result.get("priority", "low"),
                json.dumps(result.get("recommendations")),
                result.get("revised_script"),
            ),
        )
        conn.commit()


def supervise(module: str) -> None:
    log.info("supervise_start", extra={"module": module})
    try:
        with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
            metrics = _load_metrics(conn, module)
            source = _load_source(module)
            result = _call_claude(source, metrics)
            _write_review(conn, module, result)
            if result.get("priority") == "high":
                notify(
                    f"{module}: high-priority recommendation",
                    str(result.get("recommendations", "")),
                    priority="high",
                )
    except Exception as exc:
        log.exception("supervise_error", extra={"module": module})
        notify(f"supervisor errored on {module}", str(exc), priority="high")
        raise
    log.info("supervise_end", extra={"module": module})


if __name__ == "__main__":
    import sys

    supervise(sys.argv[1])
