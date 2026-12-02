from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status10_xinsider_com_markets_api import Status10XinsiderComMarketsApiOrStr


class MarketSnapshotFreshness(SdkBaseModel):
    status: Status10XinsiderComMarketsApiOrStr
    source: str
    as_of: Optional[RFC3339DateTime] = UNSET
    stale_after_s: Optional[int] = UNSET
    """Age-relative freshness bound when known. Omitted for live_sports: its as_of records compute start, while its
    two-second freshness marker starts at publication."""

    reason: Optional[str] = UNSET


class MarketSnapshotFreshnessDict(TypedDict):
    status: Status10XinsiderComMarketsApiOrStr
    source: str
    as_of: NotRequired[RFC3339DateTime]
    stale_after_s: NotRequired[int]
    reason: NotRequired[str]
