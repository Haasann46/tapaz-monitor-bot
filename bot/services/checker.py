import asyncio
from functools import partial

from bot.database.models import (
    get_all_subscriptions,
    update_last_published_at,
)
from bot.services.parser import fetch_latest_ads
from bot.services.notifier import notify_user


async def check_subscriptions(bot):
    loop = asyncio.get_running_loop()
    subs = get_all_subscriptions()

    for sub in subs:
        user_id = sub["user_id"]
        category_name = sub["category_name"]
        category_url = sub["category_url"]
        last_time = sub["last_published_at"]

        # 🔥 Selenium уходит в отдельный поток
        ads = await loop.run_in_executor(
            None,
            partial(fetch_latest_ads, category_url)
        )

        new_ads = []

        for ad in ads:
            if last_time and ad["published_at"] <= last_time:
                continue
            new_ads.append(ad)

        if new_ads:
            newest_time = max(ad["published_at"] for ad in new_ads)

            update_last_published_at(
                user_id=user_id,
                category_name=category_name,
                published_at=newest_time
            )

            await notify_user(
                bot=bot,
                user_id=user_id,
                category=category_name,
                ads=new_ads
            )

        await asyncio.sleep(1)
