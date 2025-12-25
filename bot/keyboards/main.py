from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="📌 Отслеживание")],
        [KeyboardButton(text="➕ Добавить категорию")],
        [KeyboardButton(text="➖ Удалить категорию")],
    ],
    resize_keyboard=True
)
