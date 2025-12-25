from apscheduler.schedulers.asyncio import AsyncIOScheduler
from bot.services.checker import check_subscriptions


def start_scheduler(bot):
    scheduler = AsyncIOScheduler()
    scheduler.add_job(
        check_subscriptions,
        "interval",
        minutes=15,
        args=[bot],
        id="check_subs",
        replace_existing=True
    )
    scheduler.start()
