from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from states import Signup
from keyboards import (
    cancel_keyboard,
    confirm_keyboard,
    cancel_signup_keyboard,
    main_menu,
)
from database.catalog_repo import get_workshop_card
from database.signup_repo import (
    add_signup,
    get_user_signups,
    cancel_signup,
    save_rating,
)

router = Router()


@router.callback_query(F.data.startswith("signup:"))
async def signup_start(callback: CallbackQuery, state: FSMContext, pool):
    user = await pool.fetchrow(
        "select telegram_id from users where telegram_id=$1", callback.from_user.id
    )
    if not user:
        await callback.answer("Please register first: /start", show_alert=True)
        return
    workshop_id = int(callback.data.split(":")[1])
    await state.update_data(workshop_id=workshop_id)
    await state.set_state(Signup.places)
    await callback.message.answer("How many places?", reply_markup=cancel_keyboard())
    await callback.answer()


@router.message(Signup.places)
async def places_step(message: Message, state: FSMContext, pool):
    if not message.text.isdigit() or not 1 <= int(message.text) <= 8:
        await message.answer("Please write a number from 1 to 8.")
        return
    places = int(message.text)
    data = await state.get_data()
    row = await get_workshop_card(pool, data["workshop_id"])
    await state.update_data(places=places)
    await message.answer(
        f"{row['title']}\nPlaces: {places}\nTotal: {places*row['price']} somoni",
        reply_markup=confirm_keyboard(),
    )


@router.callback_query(F.data == "confirm_signup")
async def confirm(callback: CallbackQuery, state: FSMContext, pool):
    data = await state.get_data()
    signup_id = await add_signup(
        pool, callback.from_user.id, data["workshop_id"], data["places"]
    )
    await state.clear()
    await callback.message.answer(
        f"Your signup {signup_id} is saved.", reply_markup=main_menu()
    )
    await callback.answer()


@router.message(F.text == "My signups")
async def my_signups(message: Message, pool):
    rows = await get_user_signups(pool, message.from_user.id)
    if not rows:
        await message.answer("You have no signups.")
    for row in rows:
        text = f"Signup {row['id']}: {row['title']}\nPlaces: {row['places']}\nTotal: {row['total']} somoni\nStatus: {row['status']}"
        await message.answer(
            text,
            reply_markup=(
                cancel_signup_keyboard(row["id"]) if row["status"] == "new" else None
            ),
        )


@router.callback_query(F.data.startswith("cancel_signup:"))
async def cancel_one(callback: CallbackQuery, pool):
    signup_id = int(callback.data.split(":")[1])
    result = await cancel_signup(pool, signup_id, callback.from_user.id)
    if result == "UPDATE 1":
        await callback.message.edit_text(f"Signup {signup_id} is canceled.")
    else:
        await callback.answer("This signup is not new.")
        return
    await callback.answer()


@router.callback_query(F.data.startswith("rate:"))
async def rate(callback: CallbackQuery, pool):
    _, workshop_id, stars = callback.data.split(":")
    result = await save_rating(
        pool, callback.from_user.id, int(workshop_id), int(stars)
    )
    if result is None:
        await callback.answer("You can't rate it: you have no signup.")
    else:
        await callback.answer(f"Your rating: {result}")
