# Admin commands (/stats, broadcast, role management)

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from bot.i18n.en import messages
from bot.services.user_service import UserService
from bot.workers.queue import TaskQueue

router = Router(name="admin_handlers")


@router.message(Command("stats"))
async def cmd_admin_stats(
    message: Message,
    user_service: UserService,
    task_queue: TaskQueue,
) -> None:
    if not message.from_user:
        return

    user = await user_service.get_user(message.from_user.id)
    role = user.role if user else "admin (env)"

    await message.answer(
        messages.admin_stats.format(
            queue_size=task_queue.size,
            role=role,
        )
    )
