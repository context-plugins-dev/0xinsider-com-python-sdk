from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status10 import Status10OrStr


class ExportCompleteness(SdkBaseModel):
    status: Status10OrStr
    reason: str
    sync_coverage: float


class ExportCompletenessDict(TypedDict):
    status: Status10OrStr
    reason: str
    sync_coverage: float
