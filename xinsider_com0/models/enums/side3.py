from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Side3(str, Enum):
    """The outcome this wallet nets to. A wallet holding both outcomes is listed once, on its net side; see
    ``other_outcome_shares``."""

    YES = "YES"
    NO = "NO"

    __str__ = str.__str__


Side3OrStr: TypeAlias = Annotated[Side3 | str, open_enum_validator(Side3)]
