from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src"
if str(SOURCE) not in sys.path:
    sys.path.insert(0, str(SOURCE))


class BootstrapIntegrationTest(unittest.TestCase):
    def test_bootstrap_writes_pipeline_artifacts(self) -> None:
        from kiumtoss.bootstrap import run_bootstrap

        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            report = run_bootstrap(root=root)

            self.assertEqual(report.master["status"], "accepted")
            self.assertEqual(report.kiwoom_status["status"], "stub")
            self.assertEqual(report.toss_status["status"], "stub")

            master_path = Path(report.master["master_path"])
            comparison_path = Path(report.master["comparison_path"])
            ingest_path = Path(report.ingest["raw_path"])
            normalize_path = Path(report.normalize["normalized_path"])
            event_path = Path(report.event["event_path"])
            mapping_path = Path(report.mapping["mapping_path"])
            feature_path = Path(report.feature["feature_path"])
            candidate_path = Path(report.candidate["candidate_path"])
            case_path = Path(report.research["case_path"])

            for path in [
                master_path,
                comparison_path,
                ingest_path,
                normalize_path,
                event_path,
                mapping_path,
                feature_path,
                candidate_path,
                case_path,
            ]:
                self.assertTrue(path.exists(), msg=f"missing artifact: {path}")
                self.assertTrue(str(path).startswith(str(root.resolve())))


if __name__ == "__main__":
    unittest.main()
