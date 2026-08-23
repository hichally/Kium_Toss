"""Pipeline routing."""

from __future__ import annotations


def route(source: str) -> dict[str, str]:
    return {"source": source, "status": "routed"}

