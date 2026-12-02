from __future__ import annotations

from typing import Any, Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.method import MethodOrStr
from .unions.id1 import Id1, Id1Dict


class ApiV1McpRequest(SdkBaseModel):
    jsonrpc: Literal["2.0"] = "2.0"
    """JSON-RPC protocol version; this server accepts 2.0."""

    id: OptionalNullable[Id1] = UNSET
    """Request identifier echoed exactly in one JSON-RPC response; supported notifications omit it and receive an empty
    HTTP 202."""

    method: MethodOrStr
    """MCP method to invoke."""

    params: Optional[Any] = UNSET
    """Method-specific MCP parameters."""


class ApiV1McpRequestDict(TypedDict):
    jsonrpc: Literal["2.0"]
    id: NotRequired[Id1Dict | None]
    method: MethodOrStr
    params: NotRequired[Any]
