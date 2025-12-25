from aiogram import Router, F
from aiogram.types import Message
from bot.database.models import get_subscriptions

router = Router()

@router.message(F.text == "📌 Отслеживание")
async def show_subs(message: Message):
    subs = get_subscriptions(message.from_user.id)

    if not subs:
        await message.answer(
            "❌ У тебя пока нет отслеживаемых категорий.\n\n"
            "Нажми **➕ Добавить категорию**, чтобы начать.",
            parse_mode="Markdown"
        )
        return

    text = "📌 Ты отслеживаешь:\n\n"
    for _, name in subs:
        text += f"• {name}\n"

    await message.answer(text)
