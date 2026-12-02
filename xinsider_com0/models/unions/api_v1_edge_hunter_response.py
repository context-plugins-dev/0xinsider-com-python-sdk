from __future__ import annotations

from typing import TypeAlias

from ..edge_hunter_board_response import EdgeHunterBoardResponse, EdgeHunterBoardResponseDict
from ..edge_hunter_observations_response import EdgeHunterObservationsResponse, EdgeHunterObservationsResponseDict
from ..edge_hunter_signals_response import EdgeHunterSignalsResponse, EdgeHunterSignalsResponseDict

ApiV1EdgeHunterResponse: TypeAlias = (
    EdgeHunterBoardResponse | EdgeHunterSignalsResponse | EdgeHunterObservationsResponse
)

ApiV1EdgeHunterResponseDict: TypeAlias = (
    EdgeHunterBoardResponseDict | EdgeHunterSignalsResponseDict | EdgeHunterObservationsResponseDict
)
