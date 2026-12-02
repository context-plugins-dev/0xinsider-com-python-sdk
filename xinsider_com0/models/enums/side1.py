from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side1(str, Enum):
    """Outcome side the flagged fill took."""

    YES = "yes"
    NO = "no"

    __str__ = str.__str__


Side1OrStr: TypeAlias = Annotated[Side1 | str, open_enum_validator(Side1)]
