# Incoming user requests -> instant enqueueing

from aiogram import F, Router
from aiogram.types import Message

from bot.i18n.en import messages
from bot.services.user_service import UserService
from bot.workers.queue import BotTask, TaskQueue

router = Router(name="user_tasks")


@router.message(F.text & ~F.text.startswith("/"))
async def handle_user_task(
    message: Message,
    task_queue: TaskQueue,
    user_service: UserService,
) -> None:
    if not message.from_user or not message.text:
        return

    await user_service.update_activity(message.from_user.id)

    # 1. Send immediate feedback message
    status_msg = await message.answer(
        messages.task_queued.format(pos=task_queue.size + 1)
    )

    # 2. Enqueue background task
    task = BotTask(
        task_type="echo_heavy",
        chat_id=message.chat.id,
        tg_id=message.from_user.id,
        status_message_id=status_msg.message_id,
        payload={"text": message.text},
    )

    if not await task_queue.enqueue(task):
        await status_msg.edit_text(messages.queue_full)

