from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .market2 import Market2, Market2Dict
from .sharp_money1 import SharpMoney1, SharpMoney1Dict
from .smart_money1 import SmartMoney1, SmartMoney1Dict


class SmartMoneyFlowMarket(SdkBaseModel):
    market: Market2
    sharp_money: SharpMoney1
    """Sharp-money flow aggregate for the market (canonical; smart_money is a deprecated byte-identical alias)."""

    smart_money: SmartMoney1
    """Deprecated alias of sharp_money; byte-identical. Sunset 2027-02-01 (#29352): removed from V1 on that date; read
    sharp_money."""

    timeframe: str


class SmartMoneyFlowMarketDict(TypedDict):
    market: Market2Dict
    sharp_money: SharpMoney1Dict
    smart_money: SmartMoney1Dict
    timeframe: str
