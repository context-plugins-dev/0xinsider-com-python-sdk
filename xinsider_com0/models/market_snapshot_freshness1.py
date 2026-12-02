from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status10_xinsider_com_markets_api import Status10XinsiderComMarketsApiOrStr


class MarketSnapshotFreshness1(SdkBaseModel):
    """Freshness requires the dedicated two-second post-publication marker to match the retained vintage and
    non-invalidated data timestamp; timestamp presence alone is insufficient. as_of records compute start, so
    stale_after_s is omitted rather than implying as_of plus two seconds. Missing membership is not_live only in a fresh
    source; stale membership remains stale and unreadable source data is unavailable. Repeated lookups reuse the shared
    payload and typed index for an unchanged generation."""

    status: Status10XinsiderComMarketsApiOrStr
    source: str
    as_of: Optional[RFC3339DateTime] = UNSET
    stale_after_s: Optional[int] = UNSET
    """Age-relative freshness bound when known. Omitted for live_sports: its as_of records compute start, while its
    two-second freshness marker starts at publication."""

    reason: Optional[str] = UNSET


class MarketSnapshotFreshness1Dict(TypedDict):
    status: Status10XinsiderComMarketsApiOrStr
    source: str
    as_of: NotRequired[RFC3339DateTime]
    stale_after_s: NotRequired[int]
    reason: NotRequired[str]
