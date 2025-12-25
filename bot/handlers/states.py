from aiogram.fsm.state import State, StatesGroup

class SubscriptionState(StatesGroup):
    choosing_category = State()
    removing_category = State()
