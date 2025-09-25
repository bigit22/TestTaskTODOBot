from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from aiogram.types import Message, CallbackQuery
from sqlalchemy.ext.asyncio import AsyncSession

from app.bot.keyboards import categories_kb
from app.repositories.category_repo import CategoryRepo
from app.repositories.user_repo import UserRepository
from app.services.task_service import TaskService
from app.utils.parsing import parse_user_datetime

router = Router()


class AddTaskSG(StatesGroup):
    choose_category = State()
    enter_title = State()
    enter_deadline = State()


@router.message(Command("add"))
async def add(message: Message, state: FSMContext, session: AsyncSession):
    user = await UserRepository(session).get_or_create(message.from_user.id, message.from_user.username)
    cats = await CategoryRepo(session).list_for_user(user.id)
    pairs = [(c.id, c.name) for c in cats] or [(None, "Без категории")]
    await message.answer("Выберите категорию:", reply_markup=categories_kb(pairs))
    await state.set_state(AddTaskSG.choose_category)


@router.callback_query(F.data.startswith("cat:"), AddTaskSG.choose_category)
async def choose_category(cb: CallbackQuery, state: FSMContext):
    cid_raw = cb.data.split(":")[1]
    cid = int(cid_raw) if cid_raw != "0" else None
    await state.update_data(category_id=cid)
    await cb.message.answer("Введите название задачи:")
    await state.set_state(AddTaskSG.enter_title)
    await cb.answer()


@router.message(AddTaskSG.enter_title)
async def enter_title(msg: Message, state: FSMContext):
    await state.update_data(title=msg.text.strip())
    await msg.answer("Введите дедлайн (например: 25.09.2025 14:30) или '-' если без дедлайна:")
    await state.set_state(AddTaskSG.enter_deadline)


@router.message(AddTaskSG.enter_deadline)
async def enter_deadline(msg: Message, state: FSMContext, session: AsyncSession):
    data = await state.get_data()
    raw = (msg.text or "").strip()
    due = None if raw in ("-", "—") else parse_user_datetime(raw)
    if raw not in ("-", "—") and due is None:
        await msg.answer("Не смог распознать дату. Формат: 25.09.2025 14:30 или '-'. Попробуйте снова:")
        return

    srv = TaskService(session)
    user = await UserRepository(session).get_or_create(msg.from_user.id, msg.from_user.username)
    task = await srv.add(user.id, data["category_id"], data["title"], due)
    await session.commit()
    await msg.answer(f"✅ Задача создана: {task.title}" + (f" (⏰ {due:%d.%m %H:%M})" if due else ""))
    await state.clear()
