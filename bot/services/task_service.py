import asyncio
import random
from collections.abc import Awaitable, Callable
from typing import Any

from bot.utils import escape_html, format_duration, truncate_text

ProgressCallback = Callable[[str], Awaitable[None]]

class TaskService:
    async def execute(
        self,
        task_type: str,
        payload: dict[str, Any],
        on_progress: ProgressCallback | None = None,
    ) -> str:
        """Execute heavy business logic with random duration (1-10m) and jittered updates (60s ± 20s)."""
        if task_type == "echo_heavy":
            raw_text = payload.get("text", "")
            safe_text = escape_html(raw_text)

            total_seconds = random.randint(60, 600)
            elapsed = 0

            # Immediately notify user about the estimated random duration
            if on_progress:
                await on_progress(
                    f"⏳ <b>Task started...</b> (0%)\n"
                    f"Estimated duration: <code>{format_duration(total_seconds)}</code>\n"
                    f"Input: <code>{safe_text}</code>"
                )

            while elapsed < total_seconds:
                # Step interval: 1 minute +/- 20 seconds (40..80s), capped by remaining time
                step_delay = min(random.randint(40, 80), total_seconds - elapsed)
                await asyncio.sleep(step_delay)
                elapsed += step_delay

                if on_progress and elapsed < total_seconds:
                    percent = int((elapsed / total_seconds) * 100)
                    await on_progress(
                        f"⏳ <b>Processing in background...</b> ({percent}%)\n"
                        f"Elapsed: <code>{format_duration(elapsed)} / {format_duration(total_seconds)}</code>\n"
                        f"Input: <code>{safe_text}</code>"
                    )

            result = (
                f"✅ <b>Task completed in {format_duration(total_seconds)}!</b>\n\n"
                f"Processed text:\n<code>{safe_text}</code>"
            )
            return truncate_text(result)

        raise ValueError(f"Unknown task type: {task_type}")
