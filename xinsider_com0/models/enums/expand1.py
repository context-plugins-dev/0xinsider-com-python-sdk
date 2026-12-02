from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Expand1(str, Enum):
    TRADE = "trade"

    __str__ = str.__str__


Expand1OrStr: TypeAlias = Annotated[Expand1 | str, open_enum_validator(Expand1)]
