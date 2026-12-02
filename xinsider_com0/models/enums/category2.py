from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Category2(str, Enum):
    """Canonical sport bucket (e.g. Basketball, Tennis); null when the raw category has no canonical mapping."""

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


Category2OrStr: TypeAlias = Annotated[Category2 | str, open_enum_validator(Category2)]
