from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status30XinsiderComTradersApi(str, Enum):
    LIVE = "live"
    INSUFFICIENT = "insufficient"
    STALE = "stale"
    UNKNOWN = "unknown"
    DEGRADED = "degraded"

    __str__ = str.__str__


Status30XinsiderComTradersApiOrStr: TypeAlias = Annotated[
    Status30XinsiderComTradersApi | str, open_enum_validator(Status30XinsiderComTradersApi)
]
