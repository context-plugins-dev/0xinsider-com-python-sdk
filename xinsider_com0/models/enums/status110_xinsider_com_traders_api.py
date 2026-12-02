from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status110XinsiderComTradersApi(str, Enum):
    OK = "ok"
    ERROR = "error"

    __str__ = str.__str__


Status110XinsiderComTradersApiOrStr: TypeAlias = Annotated[
    Status110XinsiderComTradersApi | str, open_enum_validator(Status110XinsiderComTradersApi)
]
