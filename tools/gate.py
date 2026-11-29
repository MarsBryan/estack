"""Check declared gate and evidence consistency, not engineering correctness."""
import argparse
import subprocess
import sys
from common import confined, context, ident, read, require, root_path, valid
from evidence import check_refs, evidence_path


def state_path(root, task):
    return confined(root, f".estack/tasks/{ident(task)}/state.json")


def issues(root, state, artifact=None):
    valid("state", state)
    problems = []
    current = context(root, artifact)
    if state["context"] != current:
        problems.append("state context stale")
    risk = state["risk"]
    if risk is None or state["id"] is None or state["type"] is None:
        problems.append("task identity incomplete")
    if (risk == "R0") != (state["type"] == "inquiry"):
        problems.append("inquiry/risk mismatch")
    required = {"G1", "G3", "G4", "G5"} if risk == "R1" else set(state["gates"])
    if risk == "R0":
        required = set()
    checks = {c["id"]: c for c in state["required_checks"]}
    if len(checks) != len(state["required_checks"]):
        problems.append("duplicate check ID")
    if risk != "R0" and not checks:
        problems.append("no required verification checks")
    if risk in ("R1", "R2", "R3") and not all(current[k] for k in ("git_commit", "worktree_sha256", "config_sha256")):
        problems.append("incomplete context")
    matched = set()
    for name, gate in state["gates"].items():
        if name in required and gate["status"] != "PASS":
            problems.append(name + " not PASS")
        if name != "G4" and name in required and not gate["reason"]:
            problems.append(name + " missing judgment record")
        for eid in gate["evidence_ids"]:
            try:
                e = read("evidence", evidence_path(root, eid))
                require(e["id"] == eid and e["task_id"] == state["id"], "identity mismatch")
                require(e["context"] == current, "stale evidence")
                require(e["status"] == "PASS", "non-PASS evidence")
                check_refs(root, e)
                if name == "G4":
                    c = checks.get(e["check_id"])
                    require(c and e["level"] == c["level"] and e["expected"] == c["criterion"], "check mismatch")
                    if e["level"] in ("L4", "L5", "L6"):
                        require(current["board"] and current["artifact_sha256"], "hardware context incomplete")
                    matched.add(e["check_id"])
            except (ValueError, OSError, RuntimeError):
                problems.append(name + " invalid evidence: " + eid)
    if set(checks) != matched:
        problems.append("required verification evidence missing")
    return problems


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", required=True)
    p.add_argument("task")
    p.add_argument("--artifact")
    a = p.parse_args()
    try:
        root = root_path(a.root)
        s = read("state", state_path(root, a.task))
        require(s["id"] == a.task, "task identity mismatch")
        problems = issues(root, s, a.artifact)
        for problem in problems:
            print(problem)
        if not problems:
            print("PASS: declared checks consistent; not independent engineering approval")
        return int(bool(problems))
    except (ValueError, OSError, RuntimeError, subprocess.SubprocessError) as e:
        print(f"BLOCKED: {type(e).__name__}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
