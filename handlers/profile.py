from aiogram import Router, F
from aiogram.types import Message
from database.user_repo import get_profile

router = Router()


@router.message(F.text == "Profile")
async def profile(message: Message, pool):
    row = await get_profile(pool, message.from_user.id)
    if not row:
        await message.answer("Please register first: /start")
        return
    await message.answer(
        f"Name: {row['name']}\n"
        f"City: {row['city']}\n"
        f"Signups: {row['signups']}\n"
        f"Spent: {row['spent']} somoni"
    )
