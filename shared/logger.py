"""Structured JSON logging compatible with Grafana Loki."""

from __future__ import annotations

import logging
import sys

from pythonjsonlogger import jsonlogger


_configured: dict[str, logging.Logger] = {}


def get_logger(name: str) -> logging.Logger:
    if name in _configured:
        return _configured[name]

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    logger.propagate = False

    handler = logging.StreamHandler(sys.stdout)
    formatter = jsonlogger.JsonFormatter(
        "%(asctime)s %(levelname)s %(name)s %(message)s",
        rename_fields={"asctime": "ts", "levelname": "level", "name": "logger"},
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    _configured[name] = logger
    return logger
