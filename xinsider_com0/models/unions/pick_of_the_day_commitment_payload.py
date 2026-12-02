from __future__ import annotations

from typing import TypeAlias

from ..pick_of_the_day_commitment_payload_v1 import PickOfTheDayCommitmentPayloadV1, PickOfTheDayCommitmentPayloadV1Dict
from ..pick_of_the_day_commitment_payload_v2 import PickOfTheDayCommitmentPayloadV2, PickOfTheDayCommitmentPayloadV2Dict

PickOfTheDayCommitmentPayload: TypeAlias = PickOfTheDayCommitmentPayloadV1 | PickOfTheDayCommitmentPayloadV2
"""Select using the entry commitment_version, never implicit payload shape. All historic v1 hashes remain unchanged."""

PickOfTheDayCommitmentPayloadDict: TypeAlias = PickOfTheDayCommitmentPayloadV1Dict | PickOfTheDayCommitmentPayloadV2Dict
