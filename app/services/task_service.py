from datetime import datetime
from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.category_repo import CategoryRepo
from app.repositories.task_repo import TaskRepo


class TaskService:
    def __init__(self, s: AsyncSession):
        self.tasks = TaskRepo(s)
        self.categories = CategoryRepo(s)

    async def add(self, user_id: int, category_id: Optional[int], title: str, due_at: Optional[datetime]):
        return await self.tasks.create(user_id, category_id, title, due_at)
