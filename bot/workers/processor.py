# Background worker pool (WorkerPool) consuming tasks

import asyncio
from aiogram import Bot
from aiogram.exceptions import TelegramBadRequest
from loguru import logger

from bot.i18n.en import messages
from bot.services.task_service import TaskService
from bot.workers.queue import BotTask, TaskQueue


class WorkerPool:
    def __init__(
        self,
        bot: Bot,
        queue: TaskQueue,
        task_service: TaskService,
        concurrency: int = 3,
    ):
        self.bot = bot
        self.queue = queue
        self.task_service = task_service
        self.concurrency = concurrency
        self._workers: list[asyncio.Task] = []

    async def start(self) -> None:
        """Spawn background worker tasks."""
        for i in range(self.concurrency):
            worker = asyncio.create_task(self._worker_loop(worker_id=i + 1))
            self._workers.append(worker)
        logger.info(f"Started {self.concurrency} background workers")

    async def stop(self) -> None:
        """Cancel all running background workers gracefully."""
        for worker in self._workers:
            worker.cancel()
        await asyncio.gather(*self._workers, return_exceptions=True)
        self._workers.clear()
        logger.info("Background workers stopped")

    async def _safe_edit_message(self, chat_id: int, message_id: int, text: str) -> None:
        """Edit status message safely, ignoring 'message is not modified' errors."""
        try:
            await self.bot.edit_message_text(
                chat_id=chat_id,
                message_id=message_id,
                text=text,
            )
        except TelegramBadRequest as e:
            logger.warning(f"Failed to edit message {message_id} in chat {chat_id}: {e}")

    async def _worker_loop(self, worker_id: int) -> None:
        while True:
            task: BotTask = await self.queue.dequeue()
            try:
                logger.info(
                    f"[Worker-{worker_id}] Processing '{task.task_type}' for user {task.tg_id}"
                )

                async def report_progress(status_text: str) -> None:
                    await self._safe_edit_message(
                        chat_id=task.chat_id,
                        message_id=task.status_message_id,
                        text=status_text,
                    )

                result_text = await self.task_service.execute(
                    task_type=task.task_type,
                    payload=task.payload,
                    on_progress=report_progress,
                )
                await self._safe_edit_message(
                    chat_id=task.chat_id,
                    message_id=task.status_message_id,
                    text=result_text,
                )
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.exception(f"[Worker-{worker_id}] Error executing task: {e}")
                await self._safe_edit_message(
                    chat_id=task.chat_id,
                    message_id=task.status_message_id,
                    text=messages.task_error,
                )
            finally:
                self.queue.task_done()

