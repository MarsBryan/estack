import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RUNNER = Path(__file__).resolve().parents[1] / "tools" / "run.py"


class RunnerTest(unittest.TestCase):
    def invoke(self, config, action, *flags):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "config.json"
            p.write_text(json.dumps(config), encoding="utf-8")
            return subprocess.run([sys.executable, str(RUNNER), "--config", str(p), action, *flags], capture_output=True, text=True)

    def test_build(self):
        result = self.invoke({"commands": {"build": [sys.executable, "-c", "print('ok')"]}}, "build")
        self.assertEqual(result.returncode, 0)
        self.assertIn("ok", result.stdout)

    def test_failure_propagates(self):
        self.assertEqual(self.invoke({"commands": {"test": [sys.executable, "-c", "raise SystemExit(7)"]}}, "test").returncode, 7)

    def test_empty_command_blocked(self):
        self.assertEqual(self.invoke({"commands": {"build": []}}, "build").returncode, 2)

    def test_flash_guard(self):
        result = self.invoke({"commands": {"flash": [sys.executable, "-c", "print('executed')"]}}, "flash")
        self.assertEqual(result.returncode, 2)
        self.assertNotIn("executed", result.stdout)

    def test_flash_authorized_simulated(self):
        result = self.invoke({"commands": {"flash": [sys.executable, "-c", "print('simulated')"]}}, "flash", "--allow-flash")
        self.assertEqual(result.returncode, 0)
        self.assertIn("simulated", result.stdout)
