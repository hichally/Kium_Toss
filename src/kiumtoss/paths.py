"""Filesystem layout helpers."""

from __future__ import annotations

import os
from pathlib import Path

ENV_VAR = "KIUMTOSS_DATA_ROOT"
SHARED_FOLDER_NAME = "market-data"


def project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def data_root(root: Path | None = None) -> Path:
    override = os.environ.get(ENV_VAR, "").strip()
    if override:
        return Path(override).expanduser().resolve()
    base = (root or project_root()).resolve()
    shared = base.parent / SHARED_FOLDER_NAME
    return shared if shared.is_dir() else base / "data"


def raw_root(root: Path | None = None) -> Path:
    return data_root(root) / "raw"


def normalized_root(root: Path | None = None) -> Path:
    return data_root(root) / "normalized"


def feature_root(root: Path | None = None) -> Path:
    return data_root(root) / "features"


def event_root(root: Path | None = None) -> Path:
    return data_root(root) / "events"


def research_root(root: Path | None = None) -> Path:
    return data_root(root) / "research"


def runtime_root(root: Path | None = None) -> Path:
    return data_root(root) / "runtime"

