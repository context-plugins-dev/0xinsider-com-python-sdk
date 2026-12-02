from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status20XinsiderComMarketsApi(str, Enum):
    LIVE = "live"
    INSUFFICIENT = "insufficient"
    STALE = "stale"
    UNKNOWN = "unknown"
    DEGRADED = "degraded"

    __str__ = str.__str__


Status20XinsiderComMarketsApiOrStr: TypeAlias = Annotated[
    Status20XinsiderComMarketsApi | str, open_enum_validator(Status20XinsiderComMarketsApi)
]
