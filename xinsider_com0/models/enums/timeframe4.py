from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Timeframe4(str, Enum):
    """Lookback window used for flow and trade-count context."""

    _1H = "1h"
    _4H = "4h"
    _24H = "24h"
    _7D = "7d"

    __str__ = str.__str__


Timeframe4OrStr: TypeAlias = Annotated[Timeframe4 | str, open_enum_validator(Timeframe4)]
