from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .response_meta import ResponseMeta, ResponseMetaDict
from .suspicious_trade import SuspiciousTrade, SuspiciousTradeDict


class ApiV1SuspiciousTradesResponse1(SdkBaseModel):
    object_: Literal["suspicious_trade"] = Field(default="suspicious_trade", alias="object")
    data: SuspiciousTrade
    meta: ResponseMeta


class ApiV1SuspiciousTradesResponse1Dict(TypedDict):
    object_: Literal["suspicious_trade"]
    data: SuspiciousTradeDict
    meta: ResponseMetaDict
