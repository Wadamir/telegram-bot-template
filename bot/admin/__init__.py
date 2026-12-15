"""
Admin router with attached permission filters

Contains handlers, services or helpers
used for bot administration and moderation.
"""

from aiogram import Router

from .filters import IsAdmin
from .handlers import router as admin_commands_router

admin_router = Router(name="admin")

# Protect all message and callback handlers inside admin_router
admin_router.message.filter(IsAdmin())
admin_router.callback_query.filter(IsAdmin())

admin_router.include_router(admin_commands_router)

__all__ = ["admin_router"]
