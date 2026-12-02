from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .freshness1 import Freshness1, Freshness1Dict
from .liquidity import Liquidity, LiquidityDict
from .market1 import Market1, Market1Dict
from .market_snapshot_trust1 import MarketSnapshotTrust1, MarketSnapshotTrust1Dict
from .outcome1 import Outcome1, Outcome1Dict
from .sports import Sports, SportsDict


class MarketSnapshot(SdkBaseModel):
    market: Market1
    outcomes: list[Outcome1]
    liquidity: Liquidity
    sports: Sports
    freshness: Freshness1
    trust: Optional[MarketSnapshotTrust1] = UNSET
    """Price and spread trust metadata. Present only when expand=trust or expand[]=trust is requested."""


class MarketSnapshotDict(TypedDict):
    market: Market1Dict
    outcomes: list[Outcome1Dict]
    liquidity: LiquidityDict
    sports: SportsDict
    freshness: Freshness1Dict
    trust: NotRequired[MarketSnapshotTrust1Dict]
