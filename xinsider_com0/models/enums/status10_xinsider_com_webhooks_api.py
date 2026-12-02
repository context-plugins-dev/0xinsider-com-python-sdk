from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status10XinsiderComWebhooksApi(str, Enum):
    """idle when no staged rotation exists, pending after prepare, and overlap after activate while both signing secrets
    are accepted."""

    IDLE = "idle"
    PENDING = "pending"
    OVERLAP = "overlap"

    __str__ = str.__str__


Status10XinsiderComWebhooksApiOrStr: TypeAlias = Annotated[
    Status10XinsiderComWebhooksApi | str, open_enum_validator(Status10XinsiderComWebhooksApi)
]
