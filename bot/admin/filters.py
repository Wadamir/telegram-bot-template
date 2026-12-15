# Access filters (IsAdmin, future IsModerator)

from aiogram.filters import BaseFilter
from aiogram.types import TelegramObject, User

from bot.services.user_service import UserService


class IsAdmin(BaseFilter):
    async def __call__(self, event: TelegramObject, user_service: UserService) -> bool:
        from_user: User | None = getattr(event, "from_user", None)
        if not from_user:
            return False
        return await user_service.is_admin(from_user.id)


class IsModerator(BaseFilter):
    """Filter for future moderator & admin commands."""

    async def __call__(self, event: TelegramObject, user_service: UserService) -> bool:
        from_user: User | None = getattr(event, "from_user", None)
        if not from_user:
            return False
        return await user_service.is_moderator(from_user.id)
