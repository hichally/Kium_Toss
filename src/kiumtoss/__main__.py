"""Command-line entry point for KiumToss."""

from __future__ import annotations

from pathlib import Path

from .bootstrap import run_bootstrap
from .version import __version__


def main() -> None:
    root = Path.cwd()
    report = run_bootstrap(root=root)
    print("KiumToss")
    print(f"Version: {__version__}")
    print("Mode: research-first")
    print("Trading: disabled")
    print(f"Master: {report.master['status']} -> {report.master['master_path']}")
    print(
        f"Master coverage: shared={report.master['shared_symbol_count']} "
        f"unique={report.master['record_count']}"
    )
    print(f"Kiwoom: {report.kiwoom_status['status']}")
    print(f"Toss: {report.toss_status['status']}")
    print(f"Bootstrap ingest: {report.ingest['status']} -> {report.ingest['raw_path']}")
    print(f"Bootstrap normalize: {report.normalize['status']} -> {report.normalize['normalized_path']}")
    print(f"Bootstrap event: {report.event['status']} -> {report.event['event_path']}")
    print(f"Bootstrap mapping: {report.mapping['status']} -> {report.mapping['mapping_path']}")
    print(f"Bootstrap feature: {report.feature['status']} -> {report.feature['feature_path']}")
    print(f"Bootstrap candidate: {report.candidate['status']} -> {report.candidate['candidate_path']}")
    print(f"Bootstrap research: {report.research['status']} -> {report.research['case_path']}")


if __name__ == "__main__":
    main()
