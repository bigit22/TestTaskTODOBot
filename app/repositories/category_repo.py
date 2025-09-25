from typing import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Category


class CategoryRepo:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def list_for_user(self, user_id: int) -> Sequence[Category]:
        stmt = (
            select(Category)
            .where((Category.user_id == user_id) | (Category.user_id.is_(None)))
            .order_by(Category.name)
        )

        categories = await self.session.execute(stmt)
        return categories.scalars().all()

    async def ensure_defaults(self):
        names = ("Аналитика", "Разработка", "Другое")
        existing = await self.session.execute(select(Category.name).where(Category.user_id.is_(None)))
        have = set(existing.scalars().all())
        for n in names:
            if n not in have:
                self.session.add(Category(user_id=None, name=n))
        await self.session.flush()
