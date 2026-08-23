"""Small configuration helpers."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from .paths import data_root


@dataclass(frozen=True)
class KiumTossConfig:
    log_dir_name: str = "logs"
    raw_dir_name: str = "raw"
    normalized_dir_name: str = "normalized"
    feature_dir_name: str = "features"
    event_dir_name: str = "events"
    research_dir_name: str = "research"


def load_config(root: Path) -> KiumTossConfig:
    path = data_root(root) / "config.json"
    if not path.is_file():
        return KiumTossConfig()
    payload = json.loads(path.read_text(encoding="utf-8"))
    return KiumTossConfig(
        log_dir_name=payload.get("log_dir_name", "logs"),
        raw_dir_name=payload.get("raw_dir_name", "raw"),
        normalized_dir_name=payload.get("normalized_dir_name", "normalized"),
        feature_dir_name=payload.get("feature_dir_name", "features"),
        event_dir_name=payload.get("event_dir_name", "events"),
        research_dir_name=payload.get("research_dir_name", "research"),
    )

