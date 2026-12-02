from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status3(str, Enum):
    """closed once Polymarket has closed trading or the market has resolved; active otherwise. The same rule labels a
    market on markets/search, markets/explore and market/{condition_id}/snapshot."""

    ACTIVE = "active"
    CLOSED = "closed"

    __str__ = str.__str__


Status3OrStr: TypeAlias = Annotated[Status3 | str, open_enum_validator(Status3)]
