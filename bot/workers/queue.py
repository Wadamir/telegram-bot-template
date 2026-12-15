# Async queue (asyncio.Queue) and task payload model (BotTask)

import asyncio
from dataclasses import dataclass, field
from typing import Any


@dataclass
class BotTask:
    task_type: str
    chat_id: int
    tg_id: int
    status_message_id: int
    payload: dict[str, Any] = field(default_factory=dict)


class TaskQueue:
    def __init__(self, maxsize: int = 100):
        self._queue: asyncio.Queue[BotTask] = asyncio.Queue(maxsize=maxsize)

    async def enqueue(self, task: BotTask) -> bool:
        """Put a task into the queue. Returns False if the queue is full."""
        if self._queue.full():
            return False
        await self._queue.put(task)
        return True

    async def dequeue(self) -> BotTask:
        """Wait for and retrieve the next task from the queue."""
        return await self._queue.get()

    def task_done(self) -> None:
        """Mark the previously dequeued task as completed."""
        self._queue.task_done()

    @property
    def size(self) -> int:
        return self._queue.qsize()
