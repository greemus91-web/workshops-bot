from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from states import Registration
from keyboards import cancel_keyboard, city_keyboard, main_menu
from database.user_repo import get_user, add_user

router = Router()


@router.message(CommandStart())
async def start(message: Message, state: FSMContext, pool):
    user = await get_user(pool, message.from_user.id)
    if user:
        await message.answer(f"Welcome back, {user['name']}!", reply_markup=main_menu())
    else:
        await state.set_state(Registration.name)
        await message.answer(
            "Welcome to Master Class! What is your name?",
            reply_markup=cancel_keyboard(),
        )


@router.message(Registration.name)
async def name_step(message: Message, state: FSMContext):
    if len(message.text) > 50:
        await message.answer("Too long. Maximum 50 letters.")
        return
    await state.update_data(name=message.text)
    await state.set_state(Registration.city)
    await message.answer("Choose your city:", reply_markup=city_keyboard())


@router.callback_query(F.data.startswith("city:"))
async def city_step(callback: CallbackQuery, state: FSMContext, pool):
    data = await state.get_data()
    name = data["name"]
    city = callback.data.split(":")[1]
    await add_user(pool, callback.from_user.id, name, city)
    await state.clear()
    await callback.message.edit_text(f"Nice to meet you, {name}!")
    await callback.message.answer("Choose an action:", reply_markup=main_menu())
    await callback.answer()


@router.message(F.text == "Cancel")
async def cancel(message: Message, state: FSMContext):
    await state.clear()
    await message.answer("Canceled. Send /start to register.", reply_markup=main_menu())
