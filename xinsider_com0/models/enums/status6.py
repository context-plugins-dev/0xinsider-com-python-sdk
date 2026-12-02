from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status6(str, Enum):
    FRESH = "fresh"
    REFRESHING = "refreshing"
    STALE = "stale"
    NOT_LIVE = "not_live"
    UNKNOWN = "unknown"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


Status6OrStr: TypeAlias = Annotated[Status6 | str, open_enum_validator(Status6)]
