from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from sqlalchemy.ext.asyncio import AsyncSession

from app.bot.keyboards import tasks_kb
from app.repositories.task_repo import TaskRepo
from app.repositories.user_repo import UserRepository

router = Router()


@router.message(Command("tasks"))
async def list_tasks(message: Message, session: AsyncSession):
    user = await UserRepository(session).get_or_create(message.from_user.id, message.from_user.username)
    tasks = await TaskRepo(session).list_active(user.id, category_id=None, limit=10, offset=0)
    if not tasks:
        await message.answer("У вас нет активных задач.")
        return
    pairs = [(t.id, f"{t.title} {f'⏰ {t.due_at:%d.%m %H:%M}' if t.due_at else ''}") for t in tasks]
    await message.answer("Активные задачи:", reply_markup=tasks_kb(pairs))


@router.message(Command("history"))
async def history(message: Message, session: AsyncSession):
    user = await UserRepository(session).get_or_create(message.from_user.id, message.from_user.username)
    tasks = await TaskRepo(session).list_done(user.id, limit=10, offset=0)
    if not tasks:
        await message.answer("История пуста.")
        return
    lines = [f"• {t.title} (готово: {t.completed_at:%d.%m %H:%M})" for t in tasks if t.completed_at]
    await message.answer("Последние выполненные:\n" + "\n".join(lines))
