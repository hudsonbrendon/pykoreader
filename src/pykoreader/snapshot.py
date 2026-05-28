"""Typed model of a KOReader telemetry snapshot."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field, fields
from typing import Any


@dataclass
class Snapshot:
    """A single telemetry snapshot sent by the KOReader plugin.

    Every field is optional: the plugin only includes what it can read. Unknown
    keys are preserved in ``extra`` so new plugin fields do not require a new
    library release to avoid data loss.
    """

    # Status / device
    reading: bool | None = None
    is_charging: bool | None = None
    wifi_connected: bool | None = None
    battery_level: int | None = None
    device_model: str | None = None
    frontlight: int | None = None
    frontlight_on: bool | None = None
    warmth: int | None = None

    # Book metadata
    book_title: str | None = None
    book_author: str | None = None
    book_series: str | None = None
    book_format: str | None = None
    book_language: str | None = None
    chapter: str | None = None

    # Progress
    progress_percent: float | None = None
    current_page: int | None = None
    total_pages: int | None = None
    pages_left: int | None = None
    pages_left_chapter: int | None = None
    time_to_finish_book_min: int | None = None
    time_to_finish_chapter_min: int | None = None

    # Habits
    reading_speed_pph: int | None = None
    reading_time_today_min: int | None = None
    pages_read_today: int | None = None
    session_time_min: int | None = None
    total_time_min: int | None = None
    annotations_count: int | None = None
    highlights_count: int | None = None
    notes_count: int | None = None

    # Device / software
    koreader_version: str | None = None

    last_seen: str | None = None  # snapshot timestamp string, as sent by the plugin

    # Forward-compatibility: any payload key not declared above.
    extra: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_payload(cls, payload: Mapping[str, Any]) -> "Snapshot":
        known = {f.name for f in fields(cls) if f.name != "extra"}
        kwargs = {k: v for k, v in payload.items() if k in known}
        extra = {k: v for k, v in payload.items() if k not in known}
        return cls(**kwargs, extra=extra)
