from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .platform_capabilities import PlatformCapabilities, PlatformCapabilitiesDict


class Platforms1(SdkBaseModel):
    polymarket: PlatformCapabilities


class Platforms1Dict(TypedDict):
    polymarket: PlatformCapabilitiesDict
