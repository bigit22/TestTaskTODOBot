from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import User


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_or_create(self, tg_user_id: int, username: Optional[str], tz: str = "Asia/Novosibirsk") -> User:
        stmt = (
            select(User)
            .where(User.tg_user_id == tg_user_id)
        )

        existent = await self.session.execute(stmt)
        user = existent.scalar_one_or_none()
        if user: return user

        new_user = User(tg_user_id=tg_user_id, username=username or "", tz=tz)
        self.session.add(new_user)
        await self.session.flush()
        return new_user
