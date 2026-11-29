import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("estack_validate", ROOT / "tools/validate.py")
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


def project():
    return v.load_data("project", ROOT / "templates/project.yaml")


def state():
    return v.load_data("state", ROOT / "templates/state.json")


def evidence():
    return {"schema_version": "1.0.0", "id": "E01", "task_id": "TASK-001",
            "check_id": "T01", "level": "L2", "status": "PASS",
            "source": {"kind": "TOOL", "actor": "test-fixture", "command": ["build"], "exit_code": 0},
            "recorded_at": "2026-01-01T00:00:00Z", "context": state()["context"],
            "expected": "build passes", "actual": "fixture result", "reason": None,
            "refs": ["logs/build.log"]}


class ContractTest(unittest.TestCase):
    def test_schemas_valid(self):
        for kind in v.KINDS:
            v.validator(kind)

    def test_templates_valid(self):
        self.assertFalse(v.errors("project", project()))
        self.assertFalse(v.errors("state", state()))

    def test_template_not_ready(self):
        p = project()
        self.assertIsNone(p["estack"]["ref"])
        self.assertTrue(all(p["tools"][k] is None for k in ("build", "flash", "test")))
        self.assertEqual(state()["status"], "CREATED")

    def test_version_rejected(self):
        for kind, factory in (("project", project), ("state", state), ("evidence", evidence)):
            for version in ("0.9.0", "1.0.1", "2.0.0", None):
                x = factory()
                x["schema_version"] = version
                self.assertTrue(v.errors(kind, x))

    def test_missing_and_unknown_fields(self):
        for kind, factory in (("project", project), ("state", state), ("evidence", evidence)):
            x = factory()
            del x["schema_version"]
            self.assertTrue(v.errors(kind, x))
            x = factory()
            x["unexpected"] = 1
            self.assertTrue(v.errors(kind, x))

    def test_project_invalid_values(self):
        for field, bad in (("build", []), ("build", "make"), ("flash", [""])):
            x = project()
            x["tools"][field] = bad
            self.assertTrue(v.errors("project", x))
        x = project()
        x["policy"]["flash_requires_approval"] = False
        self.assertTrue(v.errors("project", x))
        x = project()
        x["project"]["domains"] = ["ble", "ble"]
        self.assertTrue(v.errors("project", x))
        x = project()
        x["estack"]["ref"] = "main"
        self.assertTrue(v.errors("project", x))

    def test_state_invalid_values(self):
        for field, bad in (("risk", "R4"), ("type", "other"), ("status", "FAIL")):
            x = state()
            x[field] = bad
            self.assertTrue(v.errors("state", x))
        x = state()
        x["status"] = "PLANNED"
        self.assertTrue(v.errors("state", x))
        x.update(id="TASK-001", type="bugfix", risk="R3", status="BLOCKED")
        self.assertTrue(v.errors("state", x))
        x["blocker"] = "missing board"
        self.assertFalse(v.errors("state", x))

    def test_gate_status_and_reason(self):
        x = state()
        x["gates"]["G4"]["status"] = "NOT_RUN"
        self.assertTrue(v.errors("state", x))
        x["gates"]["G4"]["status"] = "NOT_APPLICABLE"
        self.assertTrue(v.errors("state", x))
        x["gates"]["G4"]["reason"] = "not relevant"
        self.assertFalse(v.errors("state", x))

    def test_evidence_valid_and_invalid(self):
        self.assertFalse(v.errors("evidence", evidence()))
        for field, bad in (("level", "L7"), ("status", "PENDING"), ("actual", None),
                           ("refs", []), ("recorded_at", "yesterday")):
            x = evidence()
            x[field] = bad
            self.assertTrue(v.errors("evidence", x))
        x = evidence()
        x["source"]["exit_code"] = 7
        self.assertTrue(v.errors("evidence", x))
        x = evidence()
        x["status"] = "NOT_RUN"
        self.assertTrue(v.errors("evidence", x))

    def test_structure_not_semantics(self):
        x = evidence()
        x["context"]["board"] = "old-board"
        self.assertFalse(v.errors("evidence", x))  # applicability belongs to Gate Checker

    def test_parse_rejects_invalid_data(self):
        for kind, content in (("project", "a: 1\na: 2\n"), ("project", "a: &x 1\nb: *x\n"),
                              ("project", "1: value\n"), ("project", "a: .nan\n"),
                              ("state", '{"a":1,"a":2}'), ("state", '{"a":NaN}')):
            with tempfile.TemporaryDirectory() as d:
                path = Path(d) / "data"
                path.write_text(content, encoding="utf-8")
                with self.assertRaises(ValueError):
                    v.load_data(kind, path)

    def test_cli_exit_status(self):
        self.assertEqual(v.main(["project", str(ROOT / "templates/project.yaml")]), 0)
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "data.json"
            path.write_text("{}", encoding="utf-8")
            self.assertEqual(v.main(["state", str(path)]), 1)
            path.write_text("{", encoding="utf-8")
            self.assertEqual(v.main(["state", str(path)]), 2)


if __name__ == "__main__":
    unittest.main()
