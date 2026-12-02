from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class State1(str, Enum):
    PAUSED = "paused"
    UNINITIALIZED = "uninitialized"
    STALE = "stale"
    BACKFILLING = "backfilling"
    LIVE = "live"

    __str__ = str.__str__


State1OrStr: TypeAlias = Annotated[State1 | str, open_enum_validator(State1)]
