from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from keyboards import topics_keyboard, workshops_keyboard, card_keyboard, main_menu
from database.catalog_repo import get_topics, get_workshops, get_workshop_card

router = Router()


@router.message(F.text == "Catalog")
async def catalog(message: Message, pool):
    await message.answer(
        "Choose a topic:", reply_markup=topics_keyboard(await get_topics(pool))
    )


@router.callback_query(F.data.startswith("topic:"))
async def topic(callback: CallbackQuery, pool):
    rows = await get_workshops(pool, int(callback.data.split(":")[1]))
    if not rows:
        await callback.answer("Nothing here yet.")
        return
    await callback.message.answer(
        "Choose a workshop:", reply_markup=workshops_keyboard(rows)
    )
    await callback.answer()


@router.callback_query(F.data.startswith("workshop:"))
async def workshop(callback: CallbackQuery, pool):
    row = await get_workshop_card(pool, int(callback.data.split(":")[1]))
    rating = (
        f"{row['average']:.1f} ({row['rating_count']})"
        if row["rating_count"]
        else "no ratings yet"
    )
    await callback.message.answer(
        f"{row['title']}\n"
        f"Topic: {row['topic']}\n"
        f"Price: {row['price']} somoni\n"
        f"Rating: {rating}",
        reply_markup=card_keyboard(row["id"]),
    )
    await callback.answer()
