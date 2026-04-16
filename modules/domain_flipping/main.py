"""Domain flipping module entry point.

Queries expireddomains.net and GoDaddy Auctions for expiring domains that match
configurable quality thresholds (DA, backlink count, traffic) and flags
candidates to a review queue for human purchase decisions.
"""

from __future__ import annotations

from shared.logger import get_logger
from shared.metrics import record_metric
from shared.notifier import notify

from .config import settings

log = get_logger("domain_flipping")


def _fetch_expireddomains() -> list[dict]:
    # Placeholder: scrape/query expireddomains.net.
    log.info("fetch_expireddomains")
    return []


def _fetch_godaddy_auctions() -> list[dict]:
    # Placeholder: call GoDaddy Auctions API.
    log.info("fetch_godaddy")
    return []


def _score(domain: dict) -> float:
    da = float(domain.get("domain_authority", 0))
    backlinks = float(domain.get("backlinks", 0))
    traffic = float(domain.get("traffic", 0))
    return da * 0.4 + (backlinks / 100) * 0.3 + (traffic / 1000) * 0.3


def _passes_thresholds(domain: dict) -> bool:
    return (
        domain.get("domain_authority", 0) >= settings.min_domain_authority
        and domain.get("backlinks", 0) >= settings.min_backlinks
        and domain.get("traffic", 0) >= settings.min_traffic
    )


def _flag_for_review(domain: dict, score: float) -> None:
    record_metric(
        module="domain_flipping",
        name="candidate_flagged",
        value=score,
        tags={"domain": domain.get("name", "")},
    )


def run() -> None:
    log.info("domain_flipping_run_start")
    try:
        candidates = _fetch_expireddomains() + _fetch_godaddy_auctions()
        for domain in candidates:
            if not _passes_thresholds(domain):
                continue
            score = _score(domain)
            _flag_for_review(domain, score)
    except Exception as exc:
        log.exception("domain_flipping_error")
        notify("domain_flipping errored", str(exc), priority="high")
        raise
    log.info("domain_flipping_run_end")


if __name__ == "__main__":
    run()
