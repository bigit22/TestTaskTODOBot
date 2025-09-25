from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.category_repo import CategoryRepo
from app.repositories.user_repo import UserRepository

router = Router()


@router.message(CommandStart())
async def start(message: Message, session: AsyncSession):
    await UserRepository(session).get_or_create(
        tg_user_id=message.from_user.id,
        username=message.from_user.username,
        tz="Asia/Novosibirsk"
    )
    await CategoryRepo(session).ensure_defaults()
    await session.commit()
    await message.answer(
        "Привет! Я задачник.\n"
        "Команды:\n"
        "/add — добавить задачу\n"
        "/tasks — список задач\n"
        "/history — выполненные задачи"
    )
