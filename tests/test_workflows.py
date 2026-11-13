import importlib.util
import json
import subprocess
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "choose-openai-model" / "scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


usage = load("aggregate_usage")
releases = load("release_candidates")
reports = load("report_files")
preflight = load("repository_preflight")


def event(kind, payload, timestamp="2026-11-13T00:00:00Z"):
    return {"timestamp": timestamp, "type": kind, "payload": payload}


class UsageTests(unittest.TestCase):
    def test_aggregate_privacy_dedup_and_invalid_values(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "sample.jsonl"
            context = event("turn_context", {"turn_id": "t1", "model": "test-model", "effort": "medium", "message": "PRIVATE SAMPLE"})
            good = event("token_usage_record", {"turn_id": "t1", "response_id": "r1", "usage": {"input_tokens": 100, "cached_input_tokens": 80, "output_tokens": 20, "reasoning_output_tokens": 5}})
            no_id = event("token_usage_record", {"usage": {"input_tokens": 99, "output_tokens": 99}})
            invalid = event("token_usage_record", {"response_id": "r2", "usage": {"input_tokens": 3, "cached_input_tokens": "bad", "output_tokens": 2}})
            subset = event("token_usage_record", {"response_id": "r3", "usage": {"input_tokens": 3, "cached_input_tokens": 4, "output_tokens": 2}})
            missing = event("token_usage_record", {"response_id": "r4", "usage": {"input_tokens": 7, "output_tokens": 3}})
            cumulative = event("event_msg", {"type": "token_count", "message": "PRIVATE SAMPLE"})
            old = event("token_usage_record", {"response_id": "r5", "usage": {"input_tokens": 123, "output_tokens": 9}}, "2020-01-01T00:00:00Z")
            source.write_text("\n".join(json.dumps(x) for x in (context, good, good, no_id, invalid, subset, missing, cumulative, old)) + "\nnot-json\n", encoding="utf-8")
            result = usage.aggregate([source, source], datetime(2026, 11, 13, 12, tzinfo=timezone.utc), 30)
            self.assertEqual(result["totals"]["input_tokens"], 107)
            self.assertEqual(result["totals"]["cached_input_tokens"], 80)
            self.assertEqual(result["totals"]["output_tokens"], 23)
            self.assertEqual(result["counts"]["duplicate_response_records"], 1)
            self.assertEqual(result["counts"]["invalid_usage_records"], 2)
            self.assertEqual(result["counts"]["usage_without_response_id"], 1)
            self.assertEqual(result["counts"]["cumulative_snapshots_ignored"], 1)
            self.assertEqual(result["counts"]["missing_cached_input_tokens"], 1)
            self.assertNotIn("PRIVATE SAMPLE", json.dumps(result))
            self.assertNotIn(str(source), json.dumps(result))

    def test_output_is_never_overwritten(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "source.jsonl"
            source.write_text("", encoding="utf-8")
            output = Path(temp) / "output.json"
            output.write_text("keep", encoding="utf-8")
            result = usage.main(["--source", str(source), "--output", str(output)])
            self.assertEqual(result, 1)
            self.assertEqual(output.read_text(encoding="utf-8"), "keep")


class ReportTests(unittest.TestCase):
    def test_collision_creates_unique_files(self):
        with tempfile.TemporaryDirectory() as temp:
            now = datetime(2026, 11, 13, 9, 30, 0, tzinfo=timezone.utc)
            paths = [reports.save_report(temp, str(i), now) for i in range(3)]
            self.assertEqual(len(set(paths)), 3)
            self.assertEqual([p.read_text(encoding="utf-8") for p in paths], ["0", "1", "2"])
            self.assertEqual(paths[0].name, "2026-11-13.md")


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.baseline = {"baseline_date": "2026-11-13", "models": []}
        self.new = {"id": "new-model", "released": "2026-11-14", "products": ["API"], "source": "https://developers.openai.com/api/docs/changelog"}

    def test_new_model_then_deduplicated_after_baseline_update(self):
        self.assertEqual(releases.find_candidates(self.baseline, [self.new]), [self.new])
        self.baseline["models"].append(self.new)
        self.assertEqual(releases.find_candidates(self.baseline, [self.new]), [])

    def test_old_and_duplicate_or_unofficial_records(self):
        old = {**self.new, "id": "old-model", "released": "2026-11-12"}
        self.assertEqual(releases.find_candidates(self.baseline, [old]), [])
        with self.assertRaises(ValueError):
            releases.find_candidates(self.baseline, [self.new, self.new])
        with self.assertRaises(ValueError):
            releases.find_candidates(self.baseline, [{**self.new, "source": "https://openai.com.example.test/"}])


class RepositoryPreflightTests(unittest.TestCase):
    def test_clean_dirty_diverged_and_unreachable_remote(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            remote = root / "remote.git"
            local = root / "local"

            def git(directory, *args):
                return subprocess.run(["git", "-C", str(directory), *args], check=True, capture_output=True, text=True)

            subprocess.run(["git", "init", "--bare", str(remote)], check=True, capture_output=True)
            subprocess.run(["git", "init", "-b", "main", str(local)], check=True, capture_output=True)
            git(local, "config", "user.name", "Test User")
            git(local, "config", "user.email", "test@example.invalid")
            (local / "public.txt").write_text("public", encoding="utf-8")
            git(local, "add", "public.txt")
            git(local, "commit", "-m", "initial")
            git(local, "remote", "add", "origin", str(remote))
            git(local, "push", "-u", "origin", "main")
            self.assertTrue(preflight.check_repository(local, str(remote))["remote_matches"])
            (local / "private-untracked.txt").write_text("do not commit", encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "uncommitted"):
                preflight.check_repository(local, str(remote))
            (local / "private-untracked.txt").unlink()
            (local / "public.txt").write_text("new local commit", encoding="utf-8")
            git(local, "add", "public.txt")
            git(local, "commit", "-m", "local only")
            with self.assertRaisesRegex(RuntimeError, "does not match"):
                preflight.check_repository(local, str(remote))
            missing = str(root / "missing.git")
            git(local, "remote", "set-url", "origin", missing)
            with self.assertRaisesRegex(RuntimeError, "remote check failed"):
                preflight.check_repository(local, missing)
            failed_push = subprocess.run(["git", "-C", str(local), "push", "origin", "main"], capture_output=True, text=True)
            self.assertNotEqual(failed_push.returncode, 0)


if __name__ == "__main__":
    unittest.main()
