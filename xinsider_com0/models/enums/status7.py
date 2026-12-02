from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status7(str, Enum):
    PROVIDER_BACKED = "provider_backed"
    DB_MIRROR = "db_mirror"
    COMPUTED = "computed"
    PARTIAL = "partial"
    NOT_APPLICABLE = "not_applicable"
    UNAVAILABLE = "unavailable"

    __str__ = str.__str__


Status7OrStr: TypeAlias = Annotated[Status7 | str, open_enum_validator(Status7)]
