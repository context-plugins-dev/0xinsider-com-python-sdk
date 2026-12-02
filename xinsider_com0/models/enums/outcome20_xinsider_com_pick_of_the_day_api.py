from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Outcome20XinsiderComPickOfTheDayApi(str, Enum):
    """How the pick settled, or pending."""

    PENDING = "pending"
    WIN = "win"
    LOSS = "loss"
    VOID = "void"

    __str__ = str.__str__


Outcome20XinsiderComPickOfTheDayApiOrStr: TypeAlias = Annotated[
    Outcome20XinsiderComPickOfTheDayApi | str, open_enum_validator(Outcome20XinsiderComPickOfTheDayApi)
]
