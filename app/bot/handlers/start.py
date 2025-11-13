"""
Start command handler
"""
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

from app.services.start_service import StartService

router = Router()


@router.message(Command("start"))
async def start_handler(message: Message):
    """Handle /start command"""
    service = StartService()
    text, keyboard = await service.process_start(message)
    await message.answer(text, reply_markup=keyboard)

