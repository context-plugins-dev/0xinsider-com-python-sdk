from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_quality1 import DataQuality1, DataQuality1Dict
from .position import Position, PositionDict
from .response_meta import ResponseMeta, ResponseMetaDict
from .snapshot import Snapshot, SnapshotDict


class ApiV1PositionsResponse(SdkBaseModel):
    object_: Literal["list"] = Field(default="list", alias="object")
    data: list[Position]
    data_quality: DataQuality1
    """Writer-backed age and coverage for this page; it is part of the representation and the ETag, while transport
    cache facts remain in meta."""

    has_more: bool
    next_cursor: Optional[str] = UNSET
    total: Optional[int] = UNSET
    """Total matching rows when the read model exposes a count; the key is absent when it does not."""

    snapshot: Optional[Snapshot] = UNSET
    """Present only with consistency=snapshot. Dates the frozen response rows, not the provider's underlying
    observations."""

    meta: ResponseMeta


class ApiV1PositionsResponseDict(TypedDict):
    object_: Literal["list"]
    data: list[PositionDict]
    data_quality: DataQuality1Dict
    has_more: bool
    next_cursor: NotRequired[str]
    total: NotRequired[int]
    snapshot: NotRequired[SnapshotDict]
    meta: ResponseMetaDict
