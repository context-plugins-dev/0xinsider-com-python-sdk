from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status6 import Status6OrStr


class TrustFreshness(SdkBaseModel):
    """Freshness metadata for a trust-critical value. This is separate from transport cache fields in ResponseMeta."""

    status: Status6OrStr
    as_of: Optional[RFC3339DateTime] = UNSET
    max_age_s: Optional[int] = UNSET


class TrustFreshnessDict(TypedDict):
    status: Status6OrStr
    as_of: NotRequired[RFC3339DateTime]
    max_age_s: NotRequired[int]
