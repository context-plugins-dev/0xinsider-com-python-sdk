from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MinGrade1(str, Enum):
    S = "S"
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"

    __str__ = str.__str__


MinGrade1OrStr: TypeAlias = Annotated[MinGrade1 | str, open_enum_validator(MinGrade1)]
