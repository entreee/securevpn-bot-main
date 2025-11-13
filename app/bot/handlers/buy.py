"""
Buy command handler
"""
from aiogram import Router
from aiogram.types import Message

router = Router()


@router.message()
async def buy_handler(message: Message):
    """Handle buy commands"""
    # TODO: Implement buy logic
    pass

