"""Adapter registry."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class AdapterEntry:
    name: str
    provider_type: str
    adapter: Any


class AdapterRegistry:
    def __init__(self) -> None:
        self._items: dict[str, AdapterEntry] = {}

    def register(self, entry: AdapterEntry) -> None:
        self._items[entry.name] = entry

    def get(self, name: str) -> AdapterEntry | None:
        return self._items.get(name)

    def names(self) -> list[str]:
        return sorted(self._items)

    def all(self) -> list[AdapterEntry]:
        return [self._items[name] for name in self.names()]
