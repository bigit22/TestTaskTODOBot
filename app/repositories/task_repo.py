from datetime import datetime, timezone
from functools import partial
from typing import Optional, Sequence

from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.entities.enums import TaskStatus
from app.models import Task


class TaskRepo:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, user_id: int, category_id: int | None, title: str, due_at: Optional[datetime]) -> Task:
        t = Task(user_id=user_id, category_id=category_id, title=title, due_at=due_at)
        self.session.add(t)
        await self.session.flush()
        return t

    async def list_active(self, user_id: int, category_id: int | None, limit: int, offset: int) -> Sequence[Task]:
        stmt = (
            select(Task)
            .where(Task.user_id == user_id, Task.status == TaskStatus.ACTIVE)
        )
        if category_id:
            stmt = stmt.where(Task.category_id == category_id)

        stmt = stmt.order_by(Task.due_at.is_(None), Task.due_at.asc(), Task.created_at.asc()).limit(limit).offset(
            offset)
        r = await self.session.execute(stmt)
        return r.scalars().all()

    async def list_done(self, user_id: int, limit: int, offset: int) -> Sequence[Task]:
        stmt = (
            select(Task)
            .where(Task.user_id == user_id, Task.status == TaskStatus.DONE)
            .order_by(Task.completed_at.desc()).limit(limit).offset(offset)
        )
        r = await self.session.execute(stmt)
        return r.scalars().all()

    async def mark_done_safe(self, task_id: int, user_id: int) -> bool:
        stmt = (
            update(Task)
            .where(Task.id == task_id, Task.user_id == user_id, Task.status == TaskStatus.ACTIVE)
            .values(status=TaskStatus.DONE, completed_at=partial(datetime.now, timezone.utc))
            .execution_options(synchronize_session=False)
        )
        r = await self.session.execute(stmt)
        return r.rowcount == 1
