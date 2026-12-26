from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State
from aiogram.filters import StateFilter

router = Router()


@router.message(StateFilter(None))
async def unknown(message: Message):
    await message.answer("I do not understand. Send /start")


@router.callback_query()
async def unknown_button(callback: CallbackQuery):
    await callback.answer("This button does not work now.")
