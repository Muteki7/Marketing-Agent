"""code.zip staging (SUBMISSION.md): contents, exclusions, secret scan, archive check. Uses temporary folders only."""
import shutil
import tempfile
import unittest
from pathlib import Path

from helpers import CODE
import stage_submission as ss


class Staging(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="stage-test-"))
        self.run_id = "test-stage-run"
        self.run_dir = CODE / "runs" / self.run_id
        (self.run_dir / "traces").mkdir(parents=True, exist_ok=True)
        (self.run_dir / "traces" / "case_01.jsonl").write_text("{}\n", encoding="utf-8")
        (self.run_dir / "usage.jsonl").write_text("{}\n", encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)
        shutil.rmtree(self.run_dir, ignore_errors=True)

    def test_stage_and_zip(self):
        stage_dir = self.tmp / "stage"
        ss.stage(self.run_id, stage_dir)
        names = {p.relative_to(stage_dir).as_posix() for p in stage_dir.rglob("*") if p.is_file()}
        for must in ("README.md", "requirements.txt", ".env.example", "code/run.py", "code/policy.py",
                     "code/prompts/plan.md", "code/media_cache/descriptions.json", "code/eval/run_eval.py",
                     f"code/runs/{self.run_id}/traces/case_01.jsonl", "schema_map/eval_plan.md"):
            self.assertIn(must, names)
        self.assertFalse(any("__pycache__" in n or n.endswith(".pyc") for n in names))
        self.assertFalse(any(n.startswith("dataset/") for n in names))
        self.assertEqual({n.split("/")[2] for n in names if n.startswith("code/runs/")}, {self.run_id})
        self.assertNotIn("code/main.py", names)                       # empty starter stub
        self.assertFalse(any(Path(n).name == ".env" for n in names))
        zip_path = self.tmp / "code.zip"
        ss.build_zip(stage_dir, zip_path)
        report = ss.verify_zip(zip_path)
        self.assertEqual(report["runs"], [self.run_id])
        self.assertEqual(report["nested_archives"], [])
        self.assertEqual(report["dataset_files"], [])
        missing = set(report["missing_required"]) - {"evaluation/evaluation.md", "evaluation/usage_report.md"}
        self.assertEqual(missing, set())                                # reports exist only after the final run

    def test_secret_scan(self):
        d = self.tmp / "scan"
        d.mkdir()
        (d / "ok.md").write_text("ANTHROPIC_API_KEY=\nANTHROPIC_API_KEY=sk-invalid-test\n", encoding="utf-8")
        self.assertEqual(ss.secret_scan(d, live_key=""), [])                  # placeholders are fine
        fake = "sk-" + "ant-" + "api03-" + "X" * 30                           # built at runtime: this file stays clean
        (d / "bad.py").write_text(f'key = "{fake}"\n', encoding="utf-8")
        (d / ".env").write_text("X=1\n", encoding="utf-8")
        live = "my-live-key-" + "Y" * 20
        (d / "leak.json").write_text(f'{{"k": "{live}"}}', encoding="utf-8")
        self.assertEqual(sorted(ss.secret_scan(d, live_key=live)), [".env", "bad.py", "leak.json"])


if __name__ == "__main__":
    unittest.main()
