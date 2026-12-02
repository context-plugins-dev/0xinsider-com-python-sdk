from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status7 import Status7OrStr


class TrustReconciliation(SdkBaseModel):
    """How provider-owned facts were reconciled with stored/read-model values."""

    status: Status7OrStr
    detail: Optional[str] = UNSET


class TrustReconciliationDict(TypedDict):
    status: Status7OrStr
    detail: NotRequired[str]
