from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DirectionalSource1(str, Enum):
    """degraded means directional enrichment was unavailable."""

    LIVE = "live"
    DEGRADED = "degraded"

    __str__ = str.__str__


DirectionalSource1OrStr: TypeAlias = Annotated[DirectionalSource1 | str, open_enum_validator(DirectionalSource1)]
