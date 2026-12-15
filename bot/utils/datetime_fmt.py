# Time and duration formatting

from datetime import datetime, timezone


def format_utc_now(fmt: str = "%Y-%m-%d %H:%M:%S UTC") -> str:
    return datetime.now(timezone.utc).strftime(fmt)


def format_duration(seconds: int | float) -> str:
    """Format seconds into 'MM:SS' or 'HH:MM:SS'."""
    total_seconds = max(0, int(seconds))
    hours, remainder = divmod(total_seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    if hours > 0:
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"
    return f"{minutes:02d}:{secs:02d}"
