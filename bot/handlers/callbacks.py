from aiogram import F, Router
from aiogram.types import CallbackQuery, Message

from bot.i18n.en import messages
from bot.services.user_service import UserService

router = Router(name="user_callbacks")


@router.callback_query(F.data.startswith("set_lang:"))
async def cb_set_language(callback: CallbackQuery, user_service: UserService) -> None:
    await user_service.update_activity(callback.from_user.id)

    if isinstance(callback.message, Message):
        await callback.message.edit_text(messages.lang_selected)
    await callback.answer()
