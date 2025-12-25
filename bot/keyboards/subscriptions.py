from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from bot.config import CATEGORIES


def categories_keyboard():
    buttons = [
        [InlineKeyboardButton(text=name, callback_data=name)]
        for name in CATEGORIES.keys()
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def remove_keyboard(subs):
    buttons = [
        [InlineKeyboardButton(text=name, callback_data=str(sub_id))]
        for sub_id, name in subs
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)