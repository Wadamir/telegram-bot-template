# Pure SQL/ORM queries for users table (create, find, update role)
import asyncio
from dataclasses import dataclass
from bot.db.database import Database


@dataclass
class UserRecord:
    user_id: int
    tg_id: int
    tg_username: str | None
    first_name: str | None
    last_name: str | None
    role: str
    language: str
    created_at: str | None = None
    last_active_at: str | None = None


class UserRepository:
    def __init__(self, db: Database):
        self.db = db

    def _upsert_user_sync(
        self,
        tg_id: int,
        tg_username: str | None,
        first_name: str | None,
        last_name: str | None,
        default_role: str = "user",
    ) -> UserRecord:
        with self.db.get_connection() as conn:
            conn.execute(
                """
                INSERT INTO users (tg_id, tg_username, first_name, last_name, role, last_active_at)
                VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
                ON CONFLICT(tg_id) DO UPDATE SET
                    tg_username = excluded.tg_username,
                    first_name = excluded.first_name,
                    last_name = excluded.last_name,
                    last_active_at = CURRENT_TIMESTAMP;
                """,
                (tg_id, tg_username, first_name, last_name, default_role),
            )
            conn.commit()

            row = conn.execute(
                """
                SELECT user_id, tg_id, tg_username, first_name, last_name, role, language, created_at, last_active_at
                FROM users WHERE tg_id = ?;
                """,
                (tg_id,),
            ).fetchone()

            return UserRecord(
                user_id=row["user_id"],
                tg_id=row["tg_id"],
                tg_username=row["tg_username"],
                first_name=row["first_name"],
                last_name=row["last_name"],
                role=row["role"],
                language=row["language"],
                created_at=row["created_at"],
                last_active_at=row["last_active_at"],
            )

    async def upsert_user(
        self,
        tg_id: int,
        tg_username: str | None,
        first_name: str | None,
        last_name: str | None,
        default_role: str = "user",
    ) -> UserRecord:
        """Create a new user or update profile fields by Telegram ID."""
        return await asyncio.to_thread(
            self._upsert_user_sync, tg_id, tg_username, first_name, last_name, default_role
        )

    def _get_by_tg_id_sync(self, tg_id: int) -> UserRecord | None:
        with self.db.get_connection() as conn:
            row = conn.execute(
                """
                SELECT user_id, tg_id, tg_username, first_name, last_name, role, language, created_at, last_active_at
                FROM users WHERE tg_id = ?;
                """,
                (tg_id,),
            ).fetchone()
            if not row:
                return None
            return UserRecord(
                user_id=row["user_id"],
                tg_id=row["tg_id"],
                tg_username=row["tg_username"],
                first_name=row["first_name"],
                last_name=row["last_name"],
                role=row["role"],
                language=row["language"],
                created_at=row["created_at"],
                last_active_at=row["last_active_at"],
            )

    async def get_by_tg_id(self, tg_id: int) -> UserRecord | None:
        return await asyncio.to_thread(self._get_by_tg_id_sync, tg_id)

    def _update_role_sync(self, tg_id: int, role: str) -> None:
        with self.db.get_connection() as conn:
            conn.execute("UPDATE users SET role = ? WHERE tg_id = ?;", (role, tg_id))
            conn.commit()

    async def update_role(self, tg_id: int, role: str) -> None:
        """Update user role by Telegram ID."""
        await asyncio.to_thread(self._update_role_sync, tg_id, role)

    def _touch_last_active_sync(self, tg_id: int) -> None:
        with self.db.get_connection() as conn:
            conn.execute(
                "UPDATE users SET last_active_at = CURRENT_TIMESTAMP WHERE tg_id = ?;",
                (tg_id,),
            )
            conn.commit()

    async def touch_last_active(self, tg_id: int) -> None:
        """Update user's last activity timestamp."""
        await asyncio.to_thread(self._touch_last_active_sync, tg_id)
