# Telegram Bot Clean Template

A clean, non-blocking, production-ready template for building Telegram bots in Python (`aiogram 3`).

## Key Features

- **Non-blocking execution:** Heavy tasks run in background workers via `asyncio.Queue` without freezing message handling.
- **Layered architecture:** Clear separation between `handlers`, `services`, `repositories`, `db`, and `workers`.
- **Role-based access:** Superadmin configured via `.env`, automatic user registration on `/start`, and built-in support for future moderator roles.
- **SQLite in WAL mode:** Asynchronous thread-safe database access with zero external DB dependencies.
- **Type-safe i18n:** Dataclass-based translations with English set up out of the box.
- **Docker & Makefile ready:** One-command deployment, log monitoring, and database resets.

## Project Structure

```text
telegram-bot-template/
├── bot/
│   ├── admin/               # Admin router, permission filters, and admin commands
│   ├── config/              # Pydantic environment configuration
│   ├── db/                  # SQLite database initialization (WAL mode)
│   ├── handlers/            # Thin Telegram update handlers (commands, callbacks, tasks)
│   ├── i18n/                # Type-safe message dataclasses and translations
│   ├── keyboards/           # Inline and Reply keyboards
│   ├── pipeline/            # Optional multi-step processing pipelines
│   ├── repositories/        # Data access layer (SQL queries)
│   ├── services/            # Business logic (user roles, background tasks)
│   ├── utils/               # Standalone helpers (logger, time, numbers, text formatting)
│   ├── workers/             # Async task queue and background worker pool
│   ├── __init__.py
│   ├── main.py              # Entry point and polling lifecycle
│   └── setup.py             # Dependency injection and router wiring
├── storage/                 # Persistent data volume (SQLite DB and rotated logs)
├── .dockerignore
├── .env.example
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── Makefile
└── requirements.txt
```

## Architecture Flow

```text
Telegram Update
   ├── Fast Commands (/start, /help, /language, /stats) ──> Handlers ──> Services ──> SQLite
   └── Heavy Requests ──> Handler (instant reply) ──> TaskQueue ──> WorkerPool ──> TaskService
```

## Quick Start

1. **Clone & configure environment:**

    ```bash
    git clone https://github.com/wadamir/telegram-bot-template.git
    cd telegram-bot-template
    cp .env.example .env
    ```

    Fill in `BOT_TOKEN` and `BOT_ADMIN_ID` inside `.env`.

2. **Run with Docker (recommended):**

    ```bash
    make up
    make logs
    ```

3. **Run locally without Docker:**
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python -m bot.main
    ```

## Makefile Commands

- `make up` — Build image and start bot in background
- `make down` — Stop and remove containers
- `make restart` — Rebuild and restart container cleanly
- `make logs` — Follow live container logs
- `make status` — Check container status
- `make db-reset` — Wipe SQLite database and rebuild from scratch
- `make clean` — Prune unused Docker build cache and dangling images

## License

MIT License.
