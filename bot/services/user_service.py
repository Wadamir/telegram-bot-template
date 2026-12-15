# User and role business logic (admin/moderator permission checks)

from bot.config.settings import settings
from bot.repositories.user_repo import UserRecord, UserRepository


class UserService:
    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def register_user(
        self,
        tg_id: int,
        tg_username: str | None,
        first_name: str | None,
        last_name: str | None,
    ) -> UserRecord:
        """Create or update user on /start. Promotes to admin if tg_id is in .env."""
        default_role = "admin" if tg_id in settings.admin_ids else "user"
        return await self.user_repo.upsert_user(
            tg_id=tg_id,
            tg_username=tg_username,
            first_name=first_name,
            last_name=last_name,
            default_role=default_role,
        )

    async def get_user(self, tg_id: int) -> UserRecord | None:
        return await self.user_repo.get_by_tg_id(tg_id)

    async def is_admin(self, tg_id: int) -> bool:
        """Check if user is a superadmin from .env or has 'admin' role in DB."""
        if tg_id in settings.admin_ids:
            return True
        user = await self.user_repo.get_by_tg_id(tg_id)
        return bool(user and user.role == "admin")

    async def is_moderator(self, tg_id: int) -> bool:
        """Check if user has moderator or admin privileges (for future use)."""
        if await self.is_admin(tg_id):
            return True
        user = await self.user_repo.get_by_tg_id(tg_id)
        return bool(user and user.role == "moderator")

    async def set_role(self, tg_id: int, role: str) -> None:
        """Assign a new role ('user', 'moderator', 'admin')."""
        await self.user_repo.update_role(tg_id=tg_id, role=role)

    async def update_activity(self, tg_id: int) -> None:
        """Record user's latest interaction timestamp."""
        await self.user_repo.touch_last_active(tg_id=tg_id)
