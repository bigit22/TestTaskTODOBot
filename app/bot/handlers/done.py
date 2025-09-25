from aiogram import Router, F
from aiogram.types import CallbackQuery
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.task_repo import TaskRepo
from app.repositories.user_repo import UserRepository

router = Router()


@router.callback_query(F.data.startswith("done:"))
async def mark_done(cb: CallbackQuery, session: AsyncSession):
    tid = int(cb.data.split(":")[1])
    user = await UserRepository(session).get_or_create(cb.from_user.id, cb.from_user.username)
    ok = await TaskRepo(session).mark_done_safe(tid, user.id)
    await session.commit()
    if ok:
        await cb.answer("Отмечено выполненным ✅", show_alert=False)
        await cb.message.delete()
    else:
        await cb.answer("Не удалось отметить. Возможно, уже выполнено.", show_alert=True)
