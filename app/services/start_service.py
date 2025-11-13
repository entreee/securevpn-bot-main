"""
Start service - handles /start command logic
"""
from aiogram.types import Message, InlineKeyboardMarkup
from app.services.api_client import api_client


class StartService:
    """Service for handling /start command"""
    
    async def process_start(self, message: Message) -> tuple[str, InlineKeyboardMarkup]:
        """Process /start command"""
        user_id = message.chat.id
        
        # Get or create user via API
        user = await api_client.get_user(user_id)
        if not user:
            await api_client.create_user(user_id, message.from_user.username)
        
        # Get subscription
        subscription = await api_client.get_subscription(user_id)
        
        if subscription:
            # User has subscription - show subscription info
            text = f"Ваша подписка: {subscription.get('plan_name', 'N/A')}"
        else:
            # New user - show welcome
            text = "Добро пожаловать в SecureVPN!"
        
        # TODO: Create proper keyboard
        from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
        keyboard = InlineKeyboardMarkup(inline_keyboard=[])
        
        return text, keyboard

