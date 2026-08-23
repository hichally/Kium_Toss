from __future__ import annotations

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src"
if str(SOURCE) not in sys.path:
    sys.path.insert(0, str(SOURCE))


class SmokeTest(unittest.TestCase):
    def test_import_and_version(self) -> None:
        import kiumtoss

        self.assertEqual(kiumtoss.__version__, "0.1.0-dev")

    def test_main_callable(self) -> None:
        from kiumtoss import __main__

        self.assertTrue(callable(__main__.main))


if __name__ == "__main__":
    unittest.main()

