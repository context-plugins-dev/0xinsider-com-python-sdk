from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Expand10XinsiderComMarketsApi(str, Enum):
    TRUST = "trust"

    __str__ = str.__str__


Expand10XinsiderComMarketsApiOrStr: TypeAlias = Annotated[
    Expand10XinsiderComMarketsApi | str, open_enum_validator(Expand10XinsiderComMarketsApi)
]
