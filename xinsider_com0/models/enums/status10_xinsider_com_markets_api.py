from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status10XinsiderComMarketsApi(str, Enum):
    FRESH = "fresh"
    STALE = "stale"
    AVAILABLE = "available"
    NOT_LIVE = "not_live"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


Status10XinsiderComMarketsApiOrStr: TypeAlias = Annotated[
    Status10XinsiderComMarketsApi | str, open_enum_validator(Status10XinsiderComMarketsApi)
]
