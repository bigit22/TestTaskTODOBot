import structlog
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from app.bot.handlers import routers
from app.bot.middlewares.session import SessionMiddleware
from app.config import settings

try:
    from app.utils.project_logging import setup_logging
except ImportError:
    setup_logging = None


async def main():
    if setup_logging:
        setup_logging()

    log = structlog.get_logger()

    bot = Bot(token=settings.BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher(storage=MemoryStorage())

    dp.update.middleware(SessionMiddleware())

    for router in routers:
        dp.include_router(router)

    allowed = dp.resolve_used_update_types()
    log.info("bot_start_polling", allowed_updates=allowed)
    await dp.start_polling(bot, allowed_updates=allowed)
