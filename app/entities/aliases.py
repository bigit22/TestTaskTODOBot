from datetime import datetime
from enum import Enum
from typing import Annotated, TypeVar

from sqlalchemy import String, func, Enum as SQLEnum
from sqlalchemy.orm import mapped_column


E = TypeVar('E', bound=Enum)


class SQLString:
    @classmethod
    def __class_getitem__(cls, length: int):
        return Annotated[str, mapped_column(String(length))]


class EnumField:
    def __class_getitem__(cls, enum_type: type[E]) -> type[Annotated[E, object]]:
        return Annotated[
            enum_type,
            mapped_column(
                SQLEnum(enum_type, name=f'{enum_type.__name__.lower()}_enum')
            )
        ]


DatetimeNow = Annotated[datetime, mapped_column(server_default=func.now())]
DatetimeNowUpdatable = Annotated[datetime, mapped_column(server_default=func.now(), onupdate=func.now())]
