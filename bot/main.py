"""
Application entry point.

Responsible for starting the Telegram bot process.
Initializes the event loop and runs the bot polling.
"""

import asyncio
from loguru import logger

from bot.config.settings import settings
from bot.setup import setup_bot
from bot.utils.logger import setup_logger


async def main() -> None:
    setup_logger(debug=settings.debug)
    logger.info(f"Starting bot in '{settings.app_env}' environment...")

    bot, dp = await setup_bot()

    try:
        # Delete webhook and drop pending updates on startup to avoid backlog spam
        await bot.delete_webhook(drop_pending_updates=True)
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        logger.info("Bot stopped gracefully.")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot interrupted by user or system signal.")
