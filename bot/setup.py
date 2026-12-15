"""
Application bootstrap and composition root.

Responsible for initializing and wiring together
all core components such as:
- configuration
- database
- repositories
- services
- Telegram handlers

This module defines the setup_bot() function,
which returns fully configured bot and dispatcher instances.
"""

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.enums import ParseMode
from aiogram.types import BotCommand

from bot.admin import admin_router
from bot.config.settings import settings
from bot.db.database import Database
from bot.handlers import main_router
from bot.repositories.user_repo import UserRepository
from bot.services.task_service import TaskService
from bot.services.user_service import UserService
from bot.workers.processor import WorkerPool
from bot.workers.queue import TaskQueue


async def set_default_commands(bot: Bot) -> None:
    """Register bot commands in Telegram UI menu."""
    commands = [
        BotCommand(command="start", description="Start the bot"),
        BotCommand(command="language", description="Choose language"),
        BotCommand(command="help", description="Show help"),
    ]
    await bot.set_my_commands(commands)


async def setup_bot() -> tuple[Bot, Dispatcher]:
    """Composition root: initialize and wire all application dependencies."""
    # 1. Initialize database
    db = Database(db_path=settings.db_path)
    await db.init()

    # 2. Initialize repositories & services
    user_repo = UserRepository(db=db)
    user_service = UserService(user_repo=user_repo)
    task_service = TaskService()

    # 3. Initialize Bot & Dispatcher
    session = AiohttpSession(proxy=settings.active_proxy) if settings.active_proxy else None
    bot = Bot(
        token=settings.bot_token,
        session=session,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()

    # 4. Initialize async task queue & background workers
    task_queue = TaskQueue(maxsize=settings.queue_max_size)
    worker_pool = WorkerPool(
        bot=bot,
        queue=task_queue,
        task_service=task_service,
        concurrency=settings.workers_count,
    )

    # 5. Inject dependencies into handlers & filters (aiogram DI)
    dp["user_service"] = user_service
    dp["task_service"] = task_service
    dp["task_queue"] = task_queue

    # 6. Register routers (admin_router first for priority)
    dp.include_router(admin_router)
    dp.include_router(main_router)

    # 7. Register startup & shutdown lifecycle hooks
    dp.startup.register(set_default_commands)
    dp.startup.register(worker_pool.start)
    dp.shutdown.register(worker_pool.stop)

    return bot, dp

