from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status10_xinsider_com_system_api import Status10XinsiderComSystemApiOrStr


class BackgroundJobs(SdkBaseModel):
    """Public-safe aggregate status for expected background job successful-completion heartbeats. Does not expose Redis
    keys, job names, raw errors, provider payloads, wallet addresses, or condition IDs."""

    status: Status10XinsiderComSystemApiOrStr
    checked: bool
    total: int
    healthy: int
    stale: int
    missing: int
    invalid: int
    unconfigured: int
    paused: int
    """Heavy-periodic jobs that are stale/missing/invalid while the heavy executor is disabled
    (heavy_pipeline_control.executor_mode != 'active'), so this binary does not dispatch them. Observable but expected;
    they never drive status to 'down' (paused > 0 yields 'degraded')."""


class BackgroundJobsDict(TypedDict):
    status: Status10XinsiderComSystemApiOrStr
    checked: bool
    total: int
    healthy: int
    stale: int
    missing: int
    invalid: int
    unconfigured: int
    paused: int
