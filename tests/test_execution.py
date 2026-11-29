import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import common
import evidence
import gate
import runner
import state


class ExecutionTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "test")
        (self.root / "main.c").write_text("source", encoding="utf-8")
        self.git("add", "main.c")
        self.git("commit", "-qm", "fixture")
        self.config = common.read("project", common.Path(__file__).resolve().parents[1] / "templates/project.yaml")
        self.config["estack"]["ref"] = "a" * 40
        self.config["project"]["name"] = "fixture"
        self.config["platform"]["board"] = "mock"
        self.config["tools"]["build"] = [sys.executable, "-c", "print('ok')"]
        self.config["tools"]["test"] = [sys.executable, "-c", "raise SystemExit(7)"]
        self.config["tools"]["flash"] = [sys.executable, "-c", "print('simulated')"]
        (self.root / ".estack").mkdir()
        self.write_config()

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.root), *args], check=True, capture_output=True)

    def write_config(self):
        (self.root / ".estack/project.yaml").write_text(yaml.safe_dump(self.config), encoding="utf-8")

    def init(self):
        return state.initialize(self.root, "T1", "feature", "R2")

    def update(self, s):
        return state.update(self.root, "T1", s, common.digest(gate.state_path(self.root, "T1")))

    def observation(self, s):
        log = self.root / ".estack/log.txt"
        log.write_text("fixture log", encoding="utf-8")
        return {"schema_version": "1.0.0", "id": "E1", "task_id": "T1", "check_id": "C1", "level": "L2", "status": "PASS",
                "source": {"kind": "TOOL", "actor": "fixture", "command": ["build"], "exit_code": 0},
                "recorded_at": "2026-01-01T00:00:00Z", "context": s["context"], "expected": "build passes",
                "actual": "fixture", "reason": None, "refs": [".estack/log.txt"]}

    def verified(self):
        s = self.init()
        for phase in ("PLANNED", "EXECUTING", "VERIFYING"):
            if phase == "EXECUTING":
                for name in ("G1", "G2"):
                    s["gates"][name].update(status="PASS", reason="fixture judgment")
            s["status"] = phase
            self.update(s)
        s["required_checks"] = [{"id": "C1", "level": "L2", "criterion": "build passes"}]
        for g in s["gates"].values():
            g.update(status="PASS", reason="fixture judgment")
        evidence.collect(self.root, self.observation(s))
        s["gates"]["G4"]["evidence_ids"] = ["E1"]
        return s

    def test_init_no_overwrite(self):
        self.init()
        with self.assertRaises(FileExistsError):
            self.init()

    def test_illegal_transition(self):
        s = self.init()
        s["status"] = "VERIFYING"
        with self.assertRaises(ValueError):
            self.update(s)

    def test_execution_preconditions(self):
        s = self.init()
        s["status"] = "PLANNED"
        self.update(s)
        s["status"] = "EXECUTING"
        with self.assertRaises(ValueError):
            self.update(s)
        s["gates"]["G1"].update(status="PASS", reason="requirements agreed")
        with self.assertRaises(ValueError):
            self.update(s)

    def test_cli_context_and_runner(self):
        tools = Path(__file__).resolve().parents[1] / "tools"
        out = subprocess.run([sys.executable, str(tools / "state.py"), "--root", str(self.root), "context"], capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(out.stdout), common.context(self.root))
        out = subprocess.run([sys.executable, str(tools / "run.py"), "--root", str(self.root), "test", "--run-id", "CLI", "--allow-run"], capture_output=True, text=True)
        self.assertEqual(out.returncode, 7)

    def test_compare_and_swap(self):
        s = self.init()
        s["status"] = "PLANNED"
        with self.assertRaises(ValueError):
            state.update(self.root, "T1", s, "0" * 64)

    def test_risk_downgrade(self):
        s = self.init()
        s.update(status="PLANNED", risk="R1")
        with self.assertRaises(ValueError):
            self.update(s)

    def test_complete_requires_gates(self):
        s = self.init()
        for phase in ("PLANNED", "EXECUTING", "VERIFYING"):
            if phase == "EXECUTING":
                for name in ("G1", "G2"):
                    s["gates"][name].update(status="PASS", reason="fixture judgment")
            s["status"] = phase
            self.update(s)
        s.update(status="COMPLETED", next_action=None)
        with self.assertRaises(ValueError):
            self.update(s)

    def test_complete_and_immutable(self):
        s = self.verified()
        self.assertEqual(gate.issues(self.root, s), [])
        s.update(status="COMPLETED", next_action=None)
        self.update(s)
        with self.assertRaises(ValueError):
            self.update(s)

    def test_stale_worktree(self):
        s = self.verified()
        (self.root / "main.c").write_text("changed", encoding="utf-8")
        self.assertIn("state context stale", gate.issues(self.root, s))
        s["status"] = "PLANNED"
        s["context"] = common.context(self.root)
        with self.assertRaises(ValueError):
            self.update(s)
        for g in s["gates"].values():
            g.update(status="PENDING", reason=None, evidence_ids=[])
        self.update(s)

    def test_missing_reference_and_duplicate_check(self):
        s = self.verified()
        (self.root / ".estack/log.txt").unlink()
        s["required_checks"] *= 2
        issues = gate.issues(self.root, s)
        self.assertIn("duplicate check ID", issues)
        self.assertIn("required verification evidence missing", issues)

    def test_evidence_no_overwrite_and_escape(self):
        s = self.init()
        e = self.observation(s)
        evidence.collect(self.root, e)
        with self.assertRaises(FileExistsError):
            evidence.collect(self.root, e)
        e.update(id="E2", refs=["../outside"])
        with self.assertRaises(ValueError):
            evidence.collect(self.root, e)

    def test_runner_authorization_and_exit(self):
        with self.assertRaises(ValueError):
            runner.execute(self.root, "build", "A")
        with self.assertRaises(ValueError):
            runner.execute(self.root, "flash", "A", True)
        code, log = runner.execute(self.root, "build", "A", True)
        self.assertEqual(code, 0)
        self.assertIn("ok", log.read_text())
        self.assertEqual(runner.execute(self.root, "test", "B", True)[0], 7)
        self.assertEqual(runner.execute(self.root, "flash", "C", True, True)[0], 0)
        with self.assertRaises(FileExistsError):
            runner.execute(self.root, "build", "A", True)

    def test_unconfigured_and_escape(self):
        self.config["tools"]["build"] = None
        self.write_config()
        with self.assertRaises(ValueError):
            runner.execute(self.root, "build", "A", True)
        self.config["tools"]["cwd"] = ".."
        self.write_config()
        with self.assertRaises(ValueError):
            runner.execute(self.root, "test", "A", True)

    def test_timeout(self):
        self.config["tools"]["build"] = [sys.executable, "-c", "import time; time.sleep(2)"]
        self.write_config()
        self.assertEqual(runner.execute(self.root, "build", "A", True, timeout=0.1)[0], 124)

    def test_context_config_change(self):
        s = self.verified()
        self.config["platform"]["board"] = "other"
        self.write_config()
        self.assertIn("state context stale", gate.issues(self.root, s))


if __name__ == "__main__":
    unittest.main()
