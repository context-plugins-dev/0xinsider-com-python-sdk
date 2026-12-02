from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status14(str, Enum):
    ACTIVE = "active"
    CLOSED = "closed"
    ALL = "all"

    __str__ = str.__str__


Status14OrStr: TypeAlias = Annotated[Status14 | str, open_enum_validator(Status14)]
