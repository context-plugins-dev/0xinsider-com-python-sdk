from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status10XinsiderComTradersApi(str, Enum):
    """fresh when every group is fresh, unavailable when every group is unavailable, and partial in every other case."""

    FRESH = "fresh"
    PARTIAL = "partial"
    UNKNOWN = "unknown"
    UNTRACKED = "untracked"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


Status10XinsiderComTradersApiOrStr: TypeAlias = Annotated[
    Status10XinsiderComTradersApi | str, open_enum_validator(Status10XinsiderComTradersApi)
]
