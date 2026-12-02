from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Grade1(str, Enum):
    """Grade only when status is graded; null otherwise."""

    S = "S"
    A = "A"
    B = "B"
    C = "C"
    D = "D"
    F = "F"

    __str__ = str.__str__


Grade1OrStr: TypeAlias = Annotated[Grade1 | str, open_enum_validator(Grade1)]
