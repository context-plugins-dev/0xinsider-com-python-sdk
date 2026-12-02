from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_error_model import ApiErrorModel
from ..models.mcp_json_rpc_error import McpJsonRpcError

OpenMcpEventStreamErrorBody: TypeAlias = ApiErrorModel | McpJsonRpcError | RawError


@dataclass(frozen=True, slots=True)
class _OpenMcpEventStreamError:
    def map(self, status_code: int, content: bytes) -> OpenMcpEventStreamErrorBody:
        match status_code:
            case 401 | 403 | 429 | 500:
                return decode_json[ApiErrorModel](content)
            case 405:
                return decode_json[McpJsonRpcError](content)
            case _:
                return RawError(status_code, content)


open_mcp_event_stream_error_mapper: Final[ErrorMapper[OpenMcpEventStreamErrorBody]] = _OpenMcpEventStreamError()
