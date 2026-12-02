from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Cohort1(str, Enum):
    WIDER_HOLDER = "wider_holder"
    IN_PLAY = "in_play"
    EMERGING_PILE = "emerging_pile"

    __str__ = str.__str__


Cohort1OrStr: TypeAlias = Annotated[Cohort1 | str, open_enum_validator(Cohort1)]
