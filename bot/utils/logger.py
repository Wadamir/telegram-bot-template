# Structured logging configuration for the application using Loguru

import sys
from loguru import logger


def setup_logger(debug: bool = False) -> None:
    """Configure application-wide Loguru logger."""
    logger.remove()  # Remove default handler

    log_level = "DEBUG" if debug else "INFO"

    # Console output (captured by Docker logs)
    logger.add(
        sys.stdout,
        level=log_level,
        format=(
            "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
            "<level>{message}</level>"
        ),
        colorize=True,
    )

    # File output with rotation (stored in mounted volume)
    logger.add(
        "storage/logs/bot.log",
        level=log_level,
        rotation="10 MB",
        retention="7 days",
        compression="zip",
        encoding="utf-8",
    )
