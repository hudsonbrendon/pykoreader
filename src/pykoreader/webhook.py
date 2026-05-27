"""Helpers for the KOReader webhook protocol (transport-agnostic)."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from .snapshot import Snapshot


def parse_payload(raw: Any) -> Snapshot:
    """Validate a decoded webhook body and turn it into a ``Snapshot``.

    Raises ``ValueError`` if ``raw`` is not a JSON object (mapping).
    """
    if not isinstance(raw, Mapping):
        raise ValueError("KOReader webhook payload must be a JSON object")
    return Snapshot.from_payload(raw)
