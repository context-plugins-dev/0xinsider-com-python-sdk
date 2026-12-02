from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .exact_decimal3 import ExactDecimal3, ExactDecimal3Dict


class TraderPnlExact1(SdkBaseModel):
    """Deprecated since 2026-10-27 and never sent: its one member was the lossless counterpart of the retired
    pnl.realized (#29830)."""

    realized: ExactDecimal3
    """Native Polymarket realized P&L plus credited maker and taker rebates, with fees included, from the trusted
    matching ``trader_trading_pnl.net_realized_pnl`` snapshot."""


class TraderPnlExact1Dict(TypedDict):
    realized: ExactDecimal3Dict
