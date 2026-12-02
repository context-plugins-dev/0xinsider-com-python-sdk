from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Category1(str, Enum):
    BASKETBALL = "Basketball"
    FOOTBALL = "Football"
    BASEBALL = "Baseball"
    HOCKEY = "Hockey"
    MMA = "MMA"
    BOXING = "Boxing"
    SOCCER = "Soccer"
    CRICKET = "Cricket"
    GOLF = "Golf"
    TENNIS = "Tennis"
    ESPORTS = "Esports"
    RACING = "Racing"
    TABLE_TENNIS = "Table Tennis"
    PICKLEBALL = "Pickleball"

    __str__ = str.__str__


Category1OrStr: TypeAlias = Annotated[Category1 | str, open_enum_validator(Category1)]
