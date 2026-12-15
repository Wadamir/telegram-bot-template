# Pydantic settings from .env (token, admin IDs, workers count)

import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()


class Settings(BaseModel):
    # Telegram
    bot_token: str = Field(..., min_length=10)
    admin_ids: list[int] = Field(default_factory=list)

    # Application
    app_env: str = "production"
    debug: bool = False

    # Database
    db_path: str = "storage/db/bot.sqlite3"

    # Workers & Queue
    workers_count: int = Field(default=3, ge=1, le=20)
    queue_max_size: int = Field(default=100, ge=10)

    # Network / Proxy
    http_proxy: str | None = None
    https_proxy: str | None = None

    @property
    def active_proxy(self) -> str | None:
        """Returns HTTPS proxy if set, otherwise HTTP proxy, or None."""
        return self.https_proxy or self.http_proxy or None


def load_settings() -> Settings:
    raw_admins = os.getenv("BOT_ADMIN_ID", "")
    admin_ids = [
        int(item.strip())
        for item in raw_admins.split(",")
        if item.strip().isdigit()
    ]

    return Settings(
        bot_token=os.getenv("BOT_TOKEN", ""),
        admin_ids=admin_ids,
        app_env=os.getenv("APP_ENV", "production"),
        debug=os.getenv("APP_DEBUG", "false").lower() in ("true", "1", "yes"),
        db_path=os.getenv("DB_PATH", "storage/db/bot.sqlite3"),
        workers_count=int(os.getenv("WORKERS_COUNT", "3")),
        queue_max_size=int(os.getenv("QUEUE_MAX_SIZE", "100")),
        http_proxy=os.getenv("HTTP_PROXY") or None,
        https_proxy=os.getenv("HTTPS_PROXY") or None,
    )


settings = load_settings()
