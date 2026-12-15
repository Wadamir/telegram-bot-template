# Dataclass defining all message keys (type-safe)

from dataclasses import dataclass


@dataclass(frozen=True)
class Messages:
    # Core commands
    welcome: str
    help: str
    choose_lang: str
    lang_selected: str

    # Background queue & tasks
    task_queued: str
    queue_full: str
    task_error: str

    # Admin & permissions
    access_denied: str
    admin_stats: str
