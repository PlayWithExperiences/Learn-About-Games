import importlib.util
import os
import plistlib
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "automation" / "notebooklm-daily-preflight.sh"
PLIST = ROOT / "automation" / "com.lag.notebooklm-daily-preflight.plist"
SKILL = ROOT / ".agents" / "skills" / "collect-resources-about-game" / "SKILL.md"
CONTRACT = ROOT / ".agents" / "skills" / "collect-resources-about-game" / "references" / "resource-contract.md"
VISION = ROOT / "ProjectInfo" / "ProjectVision.md"
ITEM_RUNNER = ROOT / "automation" / "run-notebooklm-item.py"
BATCH_DRIVER = ROOT / "automation" / "run-notebooklm-batch.sh"
PRUNE = ROOT / "automation" / "prune-delivered-notebooklm.py"


def load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class NotebookLMAutomationTests(unittest.TestCase):
    def test_runner_is_preflight_only_and_uses_overridable_roots(self):
        script = RUNNER.read_text(encoding="utf-8")

        self.assertIn("preflight", script)
        self.assertIn("LAG_LEARN_ROOT", script)
        self.assertIn("LAG_AI_MENTOR_ROOT", script)
        self.assertNotIn("notebooklm_producer.py publish", script)
        self.assertNotIn("codex exec", script)

    def test_runner_can_execute_a_local_fake_preflight_without_network(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            fake_learn = root / "learn"
            fake_ai = root / "ai"
            (fake_learn / "scripts").mkdir(parents=True)
            (fake_ai / "notebooklm-resources").mkdir(parents=True)
            fake_producer = fake_learn / "scripts" / "notebooklm_producer.py"
            fake_producer.write_text(
                "import json\nprint(json.dumps({'status': 'ready_to_claim'}))\n",
                encoding="utf-8",
            )
            env = os.environ.copy()
            env.update({
                "LAG_LEARN_ROOT": str(fake_learn),
                "LAG_AI_MENTOR_ROOT": str(fake_ai),
                "LAG_NOTEBOOKLM_STATE_DIR": str(root / "state"),
            })

            result = subprocess.run(
                ["/bin/zsh", str(RUNNER)],
                env=env,
                capture_output=True,
                text=True,
                check=False,
            )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("ready_to_claim", result.stdout)

    def test_launchd_template_is_not_run_at_load_and_schedules_one_probe(self):
        payload = plistlib.loads(PLIST.read_bytes())

        self.assertFalse(payload["RunAtLoad"])
        self.assertEqual(payload["StartCalendarInterval"], {"Hour": 7, "Minute": 30})
        self.assertIn("preflight", " ".join(payload["ProgramArguments"]))
        self.assertNotIn("codex exec", " ".join(payload["ProgramArguments"]))
        self.assertIn("notebooklm-daily", payload["StandardOutPath"])
        self.assertIn("notebooklm-daily", payload["StandardErrorPath"])

    def test_skill_documents_background_page_asset_export_without_download_prompt(self):
        skill = SKILL.read_text(encoding="utf-8")
        contract = CONTRACT.read_text(encoding="utf-8")

        self.assertIn("pageAssets", skill)
        self.assertIn("bundle", skill)
        self.assertIn("不要依赖 Chrome 下载弹窗", skill)
        self.assertIn("页面资产列表本身不算成功", skill)
        self.assertIn("页面资产后台路径", contract)
        self.assertIn("不要依赖 Chrome 下载弹窗", contract)

    def test_skill_documents_explicit_retry_without_automatic_reclaim(self):
        skill = SKILL.read_text(encoding="utf-8")

        self.assertIn("显式重跑", skill)
        self.assertIn("previous-generation-run-id", skill)
        self.assertIn("保留旧失败尝试", skill)

    def test_skill_requires_remote_handoff_after_ready(self):
        skill = SKILL.read_text(encoding="utf-8")
        contract = CONTRACT.read_text(encoding="utf-8")
        vision = VISION.read_text(encoding="utf-8")

        self.assertIn("`ready` 只是待交付运输态", skill)
        self.assertIn("每个成功的 ready JSON 都必须", skill)
        self.assertIn("远端回读", skill)
        self.assertNotIn("当前任务明确包含远端交付时", skill)
        self.assertNotIn("默认边界停在 ready 队列", skill)
        self.assertIn("`ready` is a validated transport state", contract)
        self.assertIn("只写入本机 `ready` JSON 不算完成", vision)
        self.assertIn("先幂等写入 PKM", vision)


class TruncatedChannelTests(unittest.TestCase):
    """2026-12-11: a piped probe output was cut at 64 KiB and still exited 0.

    The collector then called it a generation failure and spent a claim on it. These tests
    keep the two guards that turn that case into an honest, correctly labelled channel
    problem: the payload parser refuses an incomplete document, and a subprocess whose bytes
    are not complete UTF-8 is reported against the stage that was being read.
    """

    @classmethod
    def setUpClass(cls):
        cls.runner = load_module(ITEM_RUNNER, "lag_item_runner")

    def test_incomplete_studio_payload_is_a_studio_read_failure(self):
        truncated = '{"how":"already-list","panel":true,"createButtons":9,"artifacts":["卡片 1","卡片 2'
        proc = subprocess.CompletedProcess(["node", "nblm-studio-list.cjs"], 0, truncated, "")

        with self.assertRaises(self.runner.StageError) as caught:
            self.runner.studio_payload(proc, "pre-claim studio card list")

        self.assertEqual(caught.exception.stage, "studio-read")
        self.assertIn("could not be read", str(caught.exception))

    def test_undecodable_subprocess_output_is_labelled_with_the_read_stage(self):
        command = [sys.executable, "-c", "import sys; sys.stdout.buffer.write(b'{\"a\":\"\\xff\\xfe\"}')"]

        with self.assertRaises(self.runner.StageError) as caught:
            self.runner.run(command, decode_stage="studio-read")

        self.assertEqual(caught.exception.stage, "studio-read")
        self.assertIn("not complete UTF-8", str(caught.exception))

    def test_undecodable_output_keeps_the_callers_stage_when_none_is_given(self):
        command = [sys.executable, "-c", "import sys; sys.stdout.buffer.write(b'\\xff\\xfe')"]

        with self.assertRaises(self.runner.StageError) as caught:
            self.runner.run(command)

        self.assertIsNone(caught.exception.stage)

    def test_pre_claim_studio_read_runs_under_its_own_stage(self):
        source = ITEM_RUNNER.read_text(encoding="utf-8")
        call = source.index('studio_cards(require_items=True, what="pre-claim studio card list")')
        before = source[max(0, call - 500):call]
        after = source[call:call + 500]

        self.assertIn('stage = "studio-read"', before)
        self.assertIn('stage = "deck-availability"', after)


class BatchDriverBlockTests(unittest.TestCase):
    def test_driver_names_the_block_from_the_runner_marker(self):
        script = BATCH_DRIVER.read_text(encoding="utf-8")

        self.assertIn("ITEM_BLOCKED_[A-Z]+", script)
        for marker, stop in (
            ("ITEM_BLOCKED_DECK", "deck_unavailable"),
            ("ITEM_BLOCKED_STUDIO", "studio_unavailable"),
            ("ITEM_BLOCKED_CHAT", "chat_unavailable"),
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, script)
                self.assertIn(stop, script)

    def test_marker_mapping_prints_the_matching_stop_line(self):
        # Run the same case statement the driver uses against a fake log, so the mapping is
        # exercised rather than only grepped.
        script = BATCH_DRIVER.read_text(encoding="utf-8")
        start = script.index('    block=$(grep -oE')
        end = script.index('    break\n  fi', start)
        mapping = script[start:end]

        cases = {
            "ITEM_BLOCKED_DECK": "deck_unavailable",
            "ITEM_BLOCKED_STUDIO": "studio_unavailable",
            "ITEM_BLOCKED_CHAT": "chat_unavailable",
        }
        with tempfile.TemporaryDirectory() as temp_dir:
            log = Path(temp_dir) / "batch-driver.log"
            for marker, expected in cases.items():
                with self.subTest(marker=marker):
                    log.write_text(f"[claim] {{}}\n{marker} youtube-abc\n", encoding="utf-8")
                    harness = "log={}\n".format(log) + textwrap.dedent(mapping) + "    break\n"
                    result = subprocess.run(["/bin/bash", "-c", harness], capture_output=True, text=True)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertIn(f"BATCH_STOP {expected}", result.stdout)


class PruneScopeTests(unittest.TestCase):
    """2026-12-11: the uploaded media live in item directories next to the batch directory."""

    @classmethod
    def setUpClass(cls):
        cls.prune = load_module(PRUNE, "lag_prune")

    def test_item_directories_are_read_from_the_driver_log(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            runs = Path(temp_dir) / "runs"
            runs.mkdir()
            batch = runs / "batch-demo"
            batch.mkdir()
            item = runs / "2026-12-11T074158-item-abc"
            (item / "artifacts").mkdir(parents=True)
            verified_item = runs / "2026-12-11T120011-item-verified"
            verified_item.mkdir()
            other = runs / "not-an-item-directory"
            other.mkdir()
            outside = Path(temp_dir) / "outside-item-x"
            outside.mkdir()
            (batch / "batch-driver.log").write_text(
                "=== ITEM 1: youtube-abc | Title | 07:41:58\n"
                f"ITEM youtube-abc | Title | topic=x | dir={item}\n"
                f"ITEM youtube-xyz | Title | topic=x | dir={other}\n"
                f"ITEM youtube-out | Title | topic=x | dir={outside}\n",
                encoding="utf-8",
            )
            # A repair or verification run writes its own log in the same batch directory.
            (batch / "verify-driver.log").write_text(
                f"ITEM youtube-verified | Title | topic=x | dir={verified_item}\n",
                encoding="utf-8",
            )

            self.assertEqual(self.prune.batch_item_dirs(batch), [item.resolve(), verified_item.resolve()])

    def test_missing_log_or_missing_directory_is_not_guessed(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            runs = Path(temp_dir) / "runs"
            runs.mkdir()
            batch = runs / "batch-demo"
            batch.mkdir()

            self.assertEqual(self.prune.batch_item_dirs(batch), [])

            (batch / "batch-driver.log").write_text(
                f"ITEM youtube-gone | Title | topic=x | dir={runs / '2026-12-11T000000-item-gone'}\n",
                encoding="utf-8",
            )
            self.assertEqual(self.prune.batch_item_dirs(batch), [])


if __name__ == "__main__":
    unittest.main()

