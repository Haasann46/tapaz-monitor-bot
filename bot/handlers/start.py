from aiogram import Router
from aiogram.types import Message
from bot.keyboards.main import main_menu
from aiogram.filters import CommandStart

router = Router()

@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "👋 Добро пожаловать!\n\n"
        "Я буду присылать тебе *новые объявления с Tap.az* "
        "по выбранным категориям.\n\n"
        "👉 Чтобы начать, нажми **➕ Добавить категорию**.",
        reply_markup=main_menu,
        parse_mode="Markdown"
    )