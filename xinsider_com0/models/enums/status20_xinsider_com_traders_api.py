from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status20XinsiderComTradersApi(str, Enum):
    """fresh: served, and as_of carries this group's real observation or computation clock. partial: some of the group's
    fields are served and some are missing. unknown: served, and this read has no clock for it, so no age may be
    inferred. untracked: 0xinsider does not track this group for this subject, by design. unavailable: the group could
    not be served. New values may be added; treat one you do not recognize as unknown. fresh means the group is tracked
    and clocked, not that it is inside any particular tolerance: compare as_of against your own."""

    FRESH = "fresh"
    PARTIAL = "partial"
    UNKNOWN = "unknown"
    UNTRACKED = "untracked"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


Status20XinsiderComTradersApiOrStr: TypeAlias = Annotated[
    Status20XinsiderComTradersApi | str, open_enum_validator(Status20XinsiderComTradersApi)
]
