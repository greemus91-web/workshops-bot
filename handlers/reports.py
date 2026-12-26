from aiogram import Router, F
from aiogram.types import Message
from keyboards import reports_keyboard
from database.report_repo import top_three, no_signups, expensive, best_clients

router = Router()


@router.message(F.text == "Reports")
async def reports(message: Message):
    await message.answer("Choose a report:", reply_markup=reports_keyboard())


@router.message(F.text.in_({"Top 3", "No signups", "Expensive", "Best clients"}))
async def report(message: Message, pool):
    if message.text == "Top 3":
        rows = await top_three(pool)
        title = "Top 3:"
        lines = [
            f"{i}. {r['title']} - {r['places']} places" for i, r in enumerate(rows, 1)
        ]
    elif message.text == "No signups":
        rows = await no_signups(pool)
        title = "No signups:"
        lines = [f"{r['title']} ({r['topic']})" for r in rows]
    elif message.text == "Expensive":
        rows = await expensive(pool)
        title = "Expensive:"
        lines = [f"{r['title']} - {r['price']} somoni ({r['topic']})" for r in rows]
    else:
        rows = await best_clients(pool)
        title = "Best clients:"
        lines = [f"{r['name']} - {r['spent']} somoni" for r in rows]
    await message.answer(title + "\n" + ("\n".join(lines) if lines else "No data yet."))
