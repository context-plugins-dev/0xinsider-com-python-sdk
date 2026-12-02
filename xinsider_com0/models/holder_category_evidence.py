from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .category_skill_v2 import CategorySkillV2, CategorySkillV2Dict
from .enums.status20_xinsider_com_markets_api import Status20XinsiderComMarketsApiOrStr


class HolderCategoryEvidence(SdkBaseModel):
    """Current category evidence, independent of the global grade. Pick of the Day stamps only the served display
    roster; frozen entry snapshots remain unchanged."""

    status: Status20XinsiderComMarketsApiOrStr
    canonical_category: Optional[str] = UNSET
    skill: Optional[CategorySkillV2] = UNSET
    """Forward-only category evidence from observed Polymarket taker fills. Status is category eligibility, not a global
    letter grade or a guarantee of positive edge. Scores are probability differences. Unknown and degraded rows withhold
    scores. Coverage is partial; observation counts are not lifetime market counts."""


class HolderCategoryEvidenceDict(TypedDict):
    status: Status20XinsiderComMarketsApiOrStr
    canonical_category: NotRequired[str]
    skill: NotRequired[CategorySkillV2Dict]
