from __future__ import annotations

from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status10_xinsider_com_webhooks_api import Status10XinsiderComWebhooksApiOrStr


class WebhookSecretRotation(SdkBaseModel):
    status: Status10XinsiderComWebhooksApiOrStr
    """idle when no staged rotation exists, pending after prepare, and overlap after activate while both signing secrets
    are accepted."""

    overlap_expires_at: RFC3339DateTime | None
    """When the previous signing secret stops being emitted and accepted. null outside the overlap phase."""


class WebhookSecretRotationDict(TypedDict):
    status: Status10XinsiderComWebhooksApiOrStr
    overlap_expires_at: RFC3339DateTime | None
