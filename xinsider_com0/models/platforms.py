from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .platforms1 import Platforms1, Platforms1Dict


class Platforms(SdkBaseModel):
    platforms: Platforms1


class PlatformsDict(TypedDict):
    platforms: Platforms1Dict
