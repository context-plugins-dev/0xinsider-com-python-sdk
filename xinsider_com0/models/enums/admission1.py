from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Admission1(str, Enum):
    MOST_HELD_48H = "most_held_48h"

    __str__ = str.__str__


Admission1OrStr: TypeAlias = Annotated[Admission1 | str, open_enum_validator(Admission1)]
