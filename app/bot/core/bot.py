"""
Bot initialization
"""
from app.bot.core.bot_config import dp
from app.bot.handlers import handlers_routers
from app.bot.callbacks import callback_routers


async def init_dp() -> None:
    """
    Инициализирует Dispatcher:
      • подключает routers: handlers + callbacks
    """
    # Подключаем обработчиков
    for router in handlers_routers:
        dp.include_router(router)
    
    # Подключаем callback-роутеры
    for router in callback_routers:
        dp.include_router(router)

