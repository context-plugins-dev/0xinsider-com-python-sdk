from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Outcome3(str, Enum):
    """How the pick settled. Never pending: a pending pick is a sealed entry."""

    WIN = "win"
    LOSS = "loss"
    VOID = "void"

    __str__ = str.__str__


Outcome3OrStr: TypeAlias = Annotated[Outcome3 | str, open_enum_validator(Outcome3)]
