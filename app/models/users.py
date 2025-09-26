from typing import List

from sqlalchemy import BigInteger
from sqlalchemy.orm import Mapped, relationship, mapped_column

from app.entities.aliases import SQLString, DatetimeNow
from app.models import Base


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True)
    tg_user_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    username: Mapped[SQLString[64]]
    tz: Mapped[SQLString[64]]
    created_at: Mapped[DatetimeNow]

    tasks: Mapped[List["Task"]] = relationship(back_populates="user")
