from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status30_xinsider_com_traders_api import Status30XinsiderComTradersApiOrStr


class CategorySkillModelReadiness(SdkBaseModel):
    """Model-wide readiness, read in the same database snapshot as category_records. Individual category rows retain
    their own status."""

    status: Status30XinsiderComTradersApiOrStr
    model_version: str
    taxonomy_version: str
    observation_started_at: RFC3339DateTime
    as_of: RFC3339DateTime
    source_last_success_at: RFC3339DateTime | None


class CategorySkillModelReadinessDict(TypedDict):
    status: Status30XinsiderComTradersApiOrStr
    model_version: str
    taxonomy_version: str
    observation_started_at: RFC3339DateTime
    as_of: RFC3339DateTime
    source_last_success_at: RFC3339DateTime | None
