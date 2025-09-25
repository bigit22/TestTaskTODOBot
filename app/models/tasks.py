from datetime import datetime
from typing import Optional

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.entities.aliases import SQLString, EnumField, DatetimeNow
from app.entities.enums import TaskStatus
from app.models import Base


class Task(Base):
    __tablename__ = 'tasks'
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    category_id: Mapped[Optional[int]] = mapped_column(ForeignKey("categories.id"))

    title: Mapped[SQLString[128]]
    due_at: Mapped[Optional[datetime]]
    status: Mapped[EnumField[TaskStatus]] = mapped_column(default=TaskStatus.ACTIVE)
    completed_at: Mapped[Optional[datetime]]
    created_at: Mapped[DatetimeNow]
    updated_at: Mapped[DatetimeNow]

    user: Mapped["User"] = relationship(back_populates="tasks")
