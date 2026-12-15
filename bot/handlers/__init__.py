"""
Main router aggregating user handler branches and attaching them to the application

Contains message, command and callback handlers.
Handlers should be thin and delegate logic to services.
"""
from aiogram import Router

from .callbacks import router as callbacks_router
from .commands import router as commands_router
from .menu import router as menu_router
from .messages import router as messages_router
from .payments import router as payments_router
from .user_tasks import router as user_tasks_router

main_router = Router(name="main")

main_router.include_router(commands_router)
main_router.include_router(callbacks_router)
main_router.include_router(menu_router)
main_router.include_router(payments_router)
main_router.include_router(messages_router)
main_router.include_router(user_tasks_router)

__all__ = ["main_router"]

