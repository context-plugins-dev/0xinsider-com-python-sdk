from __future__ import annotations

from typing import Literal

from pydantic import ConfigDict
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.tour1 import Tour1OrStr


class TennisRanking(SdkBaseModel):
    """A provider-reported ATP/WTA singles rank with independent retrieval and expiry clocks. API-Tennis provides no
    ranking publication date. Retrieval time does not establish when the tour published the ranking."""

    model_config = ConfigDict(extra="forbid")

    rank: int
    """Provider-reported singles rank."""

    tour: Tour1OrStr
    """The player ranking tour."""

    source: Literal["api_tennis"] = "api_tennis"
    """The standings provider."""

    observed_at: RFC3339DateTime
    """Successful snapshot retrieval time in UTC, not ranking publication date."""

    expires_at: RFC3339DateTime
    """UTC deadline after which clients must hide this rank, including when an older game or pick response remains
    cached."""


class TennisRankingDict(TypedDict):
    rank: int
    tour: Tour1OrStr
    source: Literal["api_tennis"]
    observed_at: RFC3339DateTime
    expires_at: RFC3339DateTime
