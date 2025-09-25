from aiogram import BaseMiddleware

from app.database import get_async_session


class SessionMiddleware(BaseMiddleware):
    async def __call__(self, handler, event, data):
        async for session in get_async_session():
            data["session"] = session
            return await handler(event, data)
        return None
