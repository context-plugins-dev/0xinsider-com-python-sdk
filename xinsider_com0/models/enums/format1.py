from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Format1(str, Enum):
    """Serialization used for the decompressed content."""

    JSON = "json"
    NDJSON = "ndjson"
    CSV = "csv"

    __str__ = str.__str__


Format1OrStr: TypeAlias = Annotated[Format1 | str, open_enum_validator(Format1)]
