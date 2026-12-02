from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PiledOutcomeIndex1(int, Enum):
    VALUE_0 = 0
    VALUE_1 = 1

    __str__ = str.__str__


PiledOutcomeIndex1OrInt: TypeAlias = Annotated[PiledOutcomeIndex1 | int, open_enum_validator(PiledOutcomeIndex1)]
