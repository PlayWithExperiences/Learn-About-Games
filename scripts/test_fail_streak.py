import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "automation"))
import fail_streak  # noqa: E402

RUNNER = ROOT / "automation" / "fail_streak.py"


class FailStreakTests(unittest.TestCase):
    def test_missing_file_is_clean(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertEqual(fail_streak.read_state(Path(td) / "missing.json", "2026-12-24"), ("", 0))

    def test_roundtrip_same_day_and_reset_on_rollover(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "streak.json"
            fail_streak.write_state(path, "2026-12-24", "export", 2)
            self.assertEqual(fail_streak.read_state(path, "2026-12-24"), ("export", 2))
            self.assertEqual(fail_streak.read_state(path, "2026-12-25"), ("", 0))
            raw = json.loads(path.read_text())
            self.assertEqual(set(raw), {"date", "stage", "count"})
            self.assertEqual(raw, {"date": "2026-12-24", "stage": "export", "count": 2})

    def test_zero_count_clears_stage(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "streak.json"
            fail_streak.write_state(path, "2026-12-24", "export", 3)
            fail_streak.write_state(path, "2026-12-24", "export", 0)
            self.assertEqual(fail_streak.read_state(path, "2026-12-24"), ("", 0))
            self.assertEqual(json.loads(path.read_text())["stage"], "")

    def test_corrupt_or_inconsistent_file_fails_open_to_clean_state(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "streak.json"
            for body in ("not json", "[]", '{"date":"2026-12-24","stage":"export","count":"3"}',
                         '{"date":"2026-12-24","stage":"export","count":-1}'):
                path.write_text(body)
                self.assertEqual(fail_streak.read_state(path, "2026-12-24"), ("", 0), body)

    def test_cli_state_and_write_use_explicit_day(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "streak.json"
            subprocess.run([sys.executable, str(RUNNER), "write", "--file", str(path),
                            "--day", "2026-12-24", "--stage", "export", "--count", "2"], check=True)
            out = subprocess.run([sys.executable, str(RUNNER), "state", "--file", str(path),
                                  "--day", "2026-12-24"], check=True, capture_output=True, text=True).stdout
            self.assertEqual(out.strip(), "export 2")
            stale = subprocess.run([sys.executable, str(RUNNER), "state", "--file", str(path),
                                    "--day", "2026-12-25"], check=True, capture_output=True, text=True).stdout
            self.assertEqual(stale.strip(), "- 0")


if __name__ == "__main__":
    unittest.main()
