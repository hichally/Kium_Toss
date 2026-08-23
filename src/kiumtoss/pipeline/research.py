"""Research case registry."""

from __future__ import annotations

from pathlib import Path

from ..storage import ensure_storage_tree, timestamped_path, write_jsonl


def register_case(case_name: str, root: Path | None = None) -> dict[str, str]:
    roots = ensure_storage_tree(root)
    research_dir = roots["research"] / "cases"
    research_dir.mkdir(parents=True, exist_ok=True)
    case_path = timestamped_path(research_dir, "case")
    write_jsonl(case_path, {"case_name": case_name, "status": "accepted"})
    return {
        "stage": "research",
        "case_name": case_name,
        "status": "accepted",
        "case_path": str(case_path),
    }
