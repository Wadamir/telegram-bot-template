# Core commands (/start, /help, /language)

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from bot.i18n.en import messages
from bot.keyboards import get_language_keyboard
from bot.services.user_service import UserService

router = Router(name="user_commands")


@router.message(Command("start"))
async def cmd_start(message: Message, user_service: UserService) -> None:
    if not message.from_user:
        return

    await user_service.register_user(
        tg_id=message.from_user.id,
        tg_username=message.from_user.username,
        first_name=message.from_user.first_name,
        last_name=message.from_user.last_name,
    )
    await message.answer(messages.welcome)


@router.message(Command("help"))
async def cmd_help(message: Message, user_service: UserService) -> None:
    if message.from_user:
        await user_service.update_activity(message.from_user.id)
    await message.answer(messages.help)


@router.message(Command("language"))
async def cmd_language(message: Message, user_service: UserService) -> None:
    if message.from_user:
        await user_service.update_activity(message.from_user.id)
    await message.answer(
        messages.choose_lang,
        reply_markup=get_language_keyboard(),
    )

