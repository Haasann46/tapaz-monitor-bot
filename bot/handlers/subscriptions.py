from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from bot.config import CATEGORIES
from bot.handlers.states import SubscriptionState
from bot.keyboards.subscriptions import categories_keyboard, remove_keyboard
from bot.database.models import (
    add_user,
    add_subscription,
    get_subscriptions,
    remove_subscription,
    has_subscription,
)

router = Router()


# ➕ Добавить категорию — показываем список
@router.message(F.text == "➕ Добавить категорию")
async def choose_category(message: Message, state: FSMContext):
    add_user(message.from_user.id)
    await state.set_state(SubscriptionState.choosing_category)

    await message.answer(
        "➕ Выберите категорию:",
        reply_markup=categories_keyboard()
    )


# ➕ Пользователь нажал на inline-кнопку категории
@router.callback_query(SubscriptionState.choosing_category)
async def save_category(callback: CallbackQuery, state: FSMContext):
    category_name = callback.data
    category_url = CATEGORIES[category_name]
    user_id = callback.from_user.id

    # 🔒 Защита от повторного добавления
    if has_subscription(user_id, category_name):
        await callback.message.answer(
            f"ℹ️ Ты уже отслеживаешь категорию *{category_name}*.",
            parse_mode="Markdown"
        )
        await state.clear()
        return

    add_subscription(user_id, category_name, category_url)

    await callback.message.answer(
        f"✅ Категория *{category_name}* добавлена.\n"
        "Теперь я буду присылать новые объявления.",
        parse_mode="Markdown"
    )

    await state.clear()


# ➖ Удалить категорию — показываем список
@router.message(F.text == "➖ Удалить категорию")
async def choose_remove(message: Message, state: FSMContext):
    subs = get_subscriptions(message.from_user.id)

    if not subs:
        await message.answer("❌ Нет категорий для удаления")
        return

    await state.set_state(SubscriptionState.removing_category)
    await message.answer(
        "➖ Выберите категорию для удаления:",
        reply_markup=remove_keyboard(subs)
    )


# ➖ Пользователь выбрал категорию для удаления
@router.callback_query(SubscriptionState.removing_category)
async def delete_sub(callback: CallbackQuery, state: FSMContext):
    remove_subscription(int(callback.data))

    await callback.message.answer(
        "🗑 Категория удалена. Уведомления по ней больше не будут приходить."
    )

    await state.clear()
