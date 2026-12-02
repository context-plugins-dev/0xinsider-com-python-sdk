from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trust_metadata import TrustMetadata, TrustMetadataDict
from .trust_metadata1 import TrustMetadata1, TrustMetadata1Dict
from .trust_metadata2 import TrustMetadata2, TrustMetadata2Dict
from .trust_metadata3 import TrustMetadata3, TrustMetadata3Dict
from .trust_metadata5 import TrustMetadata5, TrustMetadata5Dict
from .trust_metadata6 import TrustMetadata6, TrustMetadata6Dict
from .trust_metadata7 import TrustMetadata7, TrustMetadata7Dict
from .trust_metadata8 import TrustMetadata8, TrustMetadata8Dict
from .trust_metadata9 import TrustMetadata9, TrustMetadata9Dict


class TraderTrust(SdkBaseModel):
    """Field-level trust metadata returned only when GET /api/v1/trader/{address} includes expand=trust."""

    total_pnl: TrustMetadata9
    """Since 2026-10-27 always not_computed: pnl.total is retired and never sent (#29830). The key stays so the object
    keeps its shape."""

    realized_pnl: TrustMetadata1
    """Since 2026-10-27 always not_computed: pnl.realized and pnl.exact are retired and never sent (#29830). The key
    stays so the object keeps its shape."""

    net_total_pnl: TrustMetadata2
    """Since 2026-10-27 always not_computed: pnl.net_total is retired and never sent (#29830). The key stays so the
    object keeps its shape."""

    pnl_correction: Optional[TrustMetadata3] = UNSET
    """Deprecated since 2026-10-27 and never sent: it was present only with pnl.correction, which is retired
    (#29830)."""

    unrealized_pnl: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    markets_traded: TrustMetadata5
    """Computed, owned by trader_product_scope_records (markets) and dated by the record's computed_at, since 2026-10-27
    (#29830). For a wallet that traded no sports or esports market, which never gets a record, owned by traders
    (last_synced), the completed sync that found none, and dated by it, since 2026-10-29 (#30589, #30657; owned by
    traders (markets_traded) until #30657)."""

    win_rate: TrustMetadata6
    """Computed, owned by trader_product_scope_records (win_rate) and dated by the record's computed_at, since
    2026-10-27 (#29830)."""

    daily_win_rate: TrustMetadata7
    """Since 2026-10-27 always not_computed: stats.daily_win_rate is retired and never sent (#29830). The key stays so
    the object keeps its shape."""

    total_volume: TrustMetadata8
    """Computed, owned by trader_trade_daily_rollups (in_scope_volume_total) and dated by traders.last_synced, since
    2026-10-27 (#29830)."""

    grade: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    score: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    forecast_score: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    forecast_evidence: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    rank: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    streak_tier: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    strategy: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    category_strengths: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    quant_metrics: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    last_active: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    synced_at: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    sync_status: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    category_records: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""

    category_skill_model: TrustMetadata
    """Shared source/freshness/reconciliation/completeness metadata for public API values that may be cached, stale,
    partial, computed, or provider-unavailable. Unavailable provider values must be represented with explicit metadata
    instead of fabricated zeros or empty arrays."""


class TraderTrustDict(TypedDict):
    total_pnl: TrustMetadata9Dict
    realized_pnl: TrustMetadata1Dict
    net_total_pnl: TrustMetadata2Dict
    pnl_correction: NotRequired[TrustMetadata3Dict]
    unrealized_pnl: TrustMetadataDict
    markets_traded: TrustMetadata5Dict
    win_rate: TrustMetadata6Dict
    daily_win_rate: TrustMetadata7Dict
    total_volume: TrustMetadata8Dict
    grade: TrustMetadataDict
    score: TrustMetadataDict
    forecast_score: TrustMetadataDict
    forecast_evidence: TrustMetadataDict
    rank: TrustMetadataDict
    streak_tier: TrustMetadataDict
    strategy: TrustMetadataDict
    category_strengths: TrustMetadataDict
    quant_metrics: TrustMetadataDict
    last_active: TrustMetadataDict
    synced_at: TrustMetadataDict
    sync_status: TrustMetadataDict
    category_records: TrustMetadataDict
    category_skill_model: TrustMetadataDict
