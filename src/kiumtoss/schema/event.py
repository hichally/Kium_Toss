"""Event model."""

from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Event:
    event_type: str
    category: str
    title: str
    event_time: datetime | None = None
    published_time: datetime | None = None
    received_time: datetime | None = None
    processed_time: datetime | None = None
    source: str = ""
    confidence: float | None = None

