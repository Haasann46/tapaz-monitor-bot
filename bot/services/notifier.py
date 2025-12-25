from aiogram import Bot


async def notify_user(bot: Bot, user_id: int, category: str, ads: list):
    if not ads:
        return

    text = f"🔥 Новые объявления ({category})\n\n"

    for i, ad in enumerate(ads, start=1):
        text += f"{i}. 🔗 {ad['url']}\n"

    await bot.send_message(user_id, text)
