from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Tour1(str, Enum):
    """The player ranking tour."""

    ATP = "atp"
    WTA = "wta"

    __str__ = str.__str__


Tour1OrStr: TypeAlias = Annotated[Tour1 | str, open_enum_validator(Tour1)]
