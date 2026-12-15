# English strings (default localization)

from .base import Messages


messages = Messages(
    # Core commands
    welcome=(
        "👋 <b>Welcome!</b>\n\n"
        "I am ready to process your requests asynchronously.\n"
        "Send me any text to test background processing, or use /help to see available commands."
    ),
    help=(
        "📖 <b>Available Commands:</b>\n\n"
        "/start — Restart the bot\n"
        "/language — Interface language\n"
        "/help — Show this help message"
    ),
    choose_lang="🌐 Current interface language: <b>🇬🇧 English</b>.\nSelect your language:",
    lang_selected="✅ Interface language is set to <b>🇬🇧 English</b>.",

    # Background queue & tasks
    task_queued="⏳ <b>Task queued</b> (position: {pos}). Please wait...",
    queue_full="⚠️ <b>Server is busy.</b> The task queue is full right now, please try again later.",
    task_error="❌ <b>Processing failed.</b> An unexpected error occurred while handling your request.",

    # Admin & permissions
    access_denied="⛔ <b>Access denied.</b> You do not have permission to use this command.",
    admin_stats=(
        "📊 <b>Bot Status:</b>\n\n"
        "• Tasks in queue: <code>{queue_size}</code>\n"
        "• Your role: <code>{role}</code>"
    ),
)
