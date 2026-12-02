from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TopGrade2(str, Enum):
    """Best grade present on the piled side; null when none."""

    S = "S"
    A = "A"
    B = "B"

    __str__ = str.__str__


TopGrade2OrStr: TypeAlias = Annotated[TopGrade2 | str, open_enum_validator(TopGrade2)]
