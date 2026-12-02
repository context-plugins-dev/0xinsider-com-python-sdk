from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MinGrade3(str, Enum):
    S = "S"
    A = "A"
    B = "B"

    __str__ = str.__str__


MinGrade3OrStr: TypeAlias = Annotated[MinGrade3 | str, open_enum_validator(MinGrade3)]
