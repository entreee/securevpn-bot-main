"""
Main entry point for SecureVPN Bot Main
"""
import asyncio
from loguru import logger

from app.bot.core.bot_config import bot, dp
from app.bot.core.bot import init_dp


async def main():
    """Main function to start the bot"""
    logger.info("Starting SecureVPN Bot Main...")
    
    # Initialize dispatcher
    await init_dp()
    
    # Start polling
    await dp.start_polling(bot, skip_updates=False)


if __name__ == "__main__":
    asyncio.run(main())

