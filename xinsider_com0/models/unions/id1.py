from __future__ import annotations

from typing import TypeAlias

Id1: TypeAlias = str | float
"""Request identifier echoed exactly in one JSON-RPC response; supported notifications omit it and receive an empty HTTP
202."""

Id1Dict: TypeAlias = str | float
