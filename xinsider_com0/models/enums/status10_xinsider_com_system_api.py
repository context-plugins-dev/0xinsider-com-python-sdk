from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status10XinsiderComSystemApi(str, Enum):
    OK = "ok"
    DEGRADED = "degraded"
    DOWN = "down"
    NOT_CHECKED = "not_checked"

    __str__ = str.__str__


Status10XinsiderComSystemApiOrStr: TypeAlias = Annotated[
    Status10XinsiderComSystemApi | str, open_enum_validator(Status10XinsiderComSystemApi)
]
