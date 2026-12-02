from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Outcome2(str, Enum):
    YES = "yes"
    NO = "no"
    ALL = "all"

    __str__ = str.__str__


Outcome2OrStr: TypeAlias = Annotated[Outcome2 | str, open_enum_validator(Outcome2)]
