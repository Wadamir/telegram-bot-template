# Database connection (SQLite / SQLAlchemy) and table initialization

import asyncio
import sqlite3
from pathlib import Path
from loguru import logger


class Database:
    def __init__(self, db_path: str):
        self.db_path = Path(db_path)

    def _init_db_sync(self) -> None:
        # Ensure parent directory exists (e.g. storage/db)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        with sqlite3.connect(self.db_path) as conn:
            # Enable WAL mode for better concurrent read/write performance
            conn.execute("PRAGMA journal_mode=WAL;")
            conn.execute(
                """
                    CREATE TABLE IF NOT EXISTS users (
                        user_id INTEGER PRIMARY KEY,
                        tg_id INTEGER UNIQUE,
                        tg_username TEXT,
                        first_name TEXT,
                        last_name TEXT,
                        role TEXT NOT NULL DEFAULT 'user',
                        language TEXT NOT NULL DEFAULT 'en',
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        last_active_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    );
                """
            )
            conn.commit()

    async def init(self) -> None:
        """Initialize database and create tables asynchronously."""
        await asyncio.to_thread(self._init_db_sync)
        logger.info(f"Database initialized at '{self.db_path}'")

    def get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
