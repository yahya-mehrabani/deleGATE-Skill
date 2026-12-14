"""Integration tests against real installed agent CLIs.

Each test class is gated on the CLI actually being present. When a CLI is
absent the tests are SKIPPED (reported as skipped, never as passing). These
tests exercise real provider integrations, unlike the fixture-based tests in
the other modules.
"""

import json
import os
import shutil
import sys
import unittest

sys.path.insert(0, os.path.dirname(__file__))
from helpers import DelegateTestCase, base_plan, components  # noqa: E402

from dgate.adapters import base as A  # noqa: E402


def _have(name):
    return shutil.which(name) is not None


@unittest.skipUnless(_have("opencode"),
                     "opencode CLI not installed; integration unvalidated")
class TestRealOpenCode(DelegateTestCase):
    def test_discovery_reports_real_version(self):
        registry = A.build_registry()
        descriptors = A.discover_agents()
        by_id = {d["id"]: d for d in descriptors}
        self.assertTrue(by_id["opencode"]["installed"])
        self.assertRegex(by_id["opencode"].get("version") or "", r"\d+\.\d+")
        self.assertGreaterEqual(len(registry["opencode"].known_models()), 1)

    def test_command_construction_matches_real_cli(self):
        adapter = A.get_adapter("opencode")
        execution = {"requested_model": "opencode/nemotron-3.5-lightning-free"}
        argv = adapter.build_command(execution, "/tmp/prompt.md", {})
        self.assertEqual(argv[:2], ["opencode", "run"])
        self.assertIn("--format", argv)
        self.assertEqual(argv[argv.index("-m") + 1],
                         "opencode/nemotron-3.5-lightning-free")
        self.assertTrue(adapter.capabilities()["stdin_prompt"])

    def test_parse_output_real_event_stream(self):
        adapter = A.get_adapter("opencode")
        stdout = (
            '{"type":"text","part":{"type":"text","text":"pong"}}\n'
            '{"type":"step_finish","part":{"reason":"stop","tokens":'
            '{"total":10}}}\n')
        result = adapter.parse_output(stdout, "", 0, {})
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["summary"], "pong")

    def test_in_band_error_with_exit_zero_is_failure(self):
        adapter = A.get_adapter("opencode")
        stdout = json.dumps({
            "type": "error",
            "error": {"name": "UnknownError",
                      "data": {"message": "Unexpected server error."}}})
        result = adapter.parse_output(stdout, "", 0, {})
        self.assertEqual(result["status"], "failed")
        self.assertIn("UnknownError", result["errors"][0])

    def test_end_to_end_real_execution(self):
        cfg, store, orch = components(self.repo)
        plan = base_plan(id="T1", profile="research", mode="single",
                         description="Reply with exactly the word: pong",
                         roles=["researcher"], eligible_agents=["opencode"],
                         isolation="shared")
        cfg["agents"]["allow"] = ["opencode"]
        run = orch.create_run_from_plan("real-opencode", plan)
        orch.execute(run["run_id"], poll_interval=1.0, max_seconds=180)
        executions = store.list_executions(run["run_id"])
        self.assertTrue(executions)
        results = [store.get_result(run["run_id"], e["execution_id"])
                   for e in executions]
        self.assertTrue(all(r is not None for r in results))
        statuses = {r["status"] for r in results}
        self.assertTrue(statuses <= {"completed", "failed"},
                        "unexpected statuses: %s" % statuses)
        if statuses == {"failed"}:
            errors = " | ".join(err for r in results for err in r["errors"])
            self.fail("real opencode execution failed (provider-side): %s"
                      % errors[:500])
        joined = " ".join((r["summary"] or "") for r in results)
        self.assertIn("pong", joined.lower())


@unittest.skipUnless(_have("herdr"),
                     "herdr CLI not installed and no authoritative install "
                     "source exists; integration unvalidated")
class TestRealHerdr(unittest.TestCase):
    def test_help_reference(self):
        proc = subprocess_run(["herdr", "--help"])
        self.assertEqual(proc.returncode, 0)


@unittest.skipUnless(_have("claude"),
                     "claude CLI not installed; integration unvalidated")
class TestRealClaude(unittest.TestCase):
    pass


@unittest.skipUnless(_have("codex"),
                     "codex CLI not installed; integration unvalidated")
class TestRealCodex(unittest.TestCase):
    pass


@unittest.skipUnless(_have("gemini"),
                     "gemini CLI not installed; integration unvalidated")
class TestRealGemini(unittest.TestCase):
    pass


def subprocess_run(argv):
    import subprocess
    return subprocess.run(argv, capture_output=True, text=True, timeout=60)


if __name__ == "__main__":
    unittest.main()
