from aiogram.fsm.state import State, StatesGroup


class Registration(StatesGroup):
    name = State()
    city = State()


class Signup(StatesGroup):
    places = State()
