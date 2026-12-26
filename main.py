import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from config import BOT_TOKEN, DATABASE_URL
from database.db import create_tables
from handlers.registration import router as registration_router
from handlers.catalog import router as catalog_router
from handlers.signups import router as signups_router
from handlers.profile import router as profile_router
from handlers.reports import router as reports_router
from handlers.other import router as other_router
import asyncpg


async def main():
    bot = Bot(BOT_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())
    pool = await asyncpg.create_pool(DATABASE_URL)
    await create_tables(pool)
    dp["pool"] = pool
    dp.include_routers(
        registration_router,
        catalog_router,
        signups_router,
        profile_router,
        reports_router,
        other_router,
    )
    try:
        await dp.start_polling(bot)
    finally:
        await pool.close()
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
