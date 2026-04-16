"""APScheduler cron definitions for per-module supervision cadences."""

from __future__ import annotations

from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

from shared.logger import get_logger

from .claude_supervisor import supervise

log = get_logger("supervisor.schedules")


def build_scheduler() -> BlockingScheduler:
    scheduler = BlockingScheduler(timezone="UTC")

    # crypto_arbitrage — every 3 hours (within the 2–4h window)
    scheduler.add_job(
        supervise,
        CronTrigger(hour="*/3"),
        args=["crypto_arbitrage"],
        id="supervise_crypto_arbitrage",
    )

    # affiliate_content — weekly on Monday 09:00 UTC
    scheduler.add_job(
        supervise,
        CronTrigger(day_of_week="mon", hour=9, minute=0),
        args=["affiliate_content"],
        id="supervise_affiliate_content",
    )

    # api_reselling — every 4 days at 10:00 UTC
    scheduler.add_job(
        supervise,
        CronTrigger(day="*/4", hour=10, minute=0),
        args=["api_reselling"],
        id="supervise_api_reselling",
    )

    # ai_content_licensing — weekly on Thursday 11:00 UTC
    scheduler.add_job(
        supervise,
        CronTrigger(day_of_week="thu", hour=11, minute=0),
        args=["ai_content_licensing"],
        id="supervise_ai_content_licensing",
    )

    # domain_flipping — monthly on the 1st at 12:00 UTC
    scheduler.add_job(
        supervise,
        CronTrigger(day=1, hour=12, minute=0),
        args=["domain_flipping"],
        id="supervise_domain_flipping",
    )

    return scheduler


if __name__ == "__main__":
    log.info("scheduler_starting")
    build_scheduler().start()
