"""Manage persistent task state with explicit transitions and optimistic locking."""
import argparse
import json
import subprocess
import sys
from common import atomic_json, confined, context, digest, lock, read, require, root_path, valid
from gate import issues, state_path
from validate import ROOT

TRANSITIONS = {"CREATED": {"PLANNED", "BLOCKED"}, "PLANNED": {"EXECUTING", "BLOCKED", "PARTIAL"},
               "EXECUTING": {"PLANNED", "VERIFYING", "BLOCKED", "PARTIAL"},
               "VERIFYING": {"PLANNED", "EXECUTING", "COMPLETED", "BLOCKED", "PARTIAL"},
               "BLOCKED": {"PLANNED"}, "PARTIAL": {"PLANNED"}, "COMPLETED": set()}


def initialize(root, task, kind, risk, artifact=None):
    path = state_path(root, task)
    s = read("state", ROOT / "templates/state.json")
    s.update(id=task, type=kind, risk=risk, context=context(root, artifact))
    require((risk == "R0") == (kind == "inquiry"), "inquiry/risk mismatch")
    valid("state", s)
    with lock(path):
        atomic_json(path, s, create=True)
    return s


def update(root, task, candidate, expected, artifact=None):
    path = state_path(root, task)
    valid("state", candidate)
    with lock(path):
        require(digest(path) == expected, "state changed; reload")
        old = read("state", path)
        require(old["id"] == candidate["id"] == task and old["type"] == candidate["type"], "identity changed")
        require(old["status"] != "COMPLETED", "completed task immutable")
        require(candidate["risk"] in ("R0", "R1", "R2", "R3") and old["risk"] <= candidate["risk"], "risk downgrade")
        require((candidate["risk"] == "R0") == (candidate["type"] == "inquiry"), "inquiry/risk mismatch")
        target = candidate["status"]
        require(target == old["status"] or target in TRANSITIONS[old["status"]], "illegal transition")
        current = context(root, artifact)
        require(candidate["context"] == current, "candidate context stale")
        if old["context"] != current or old["risk"] != candidate["risk"]:
            require(target == "PLANNED" and all(g["status"] == "PENDING" and not g["evidence_ids"] for g in candidate["gates"].values()), "replan and reset gates")
        if old["status"] in ("BLOCKED", "PARTIAL") and target == "PLANNED":
            require(candidate["blocker"] is None, "resolve blocker before resume")
        if target == "EXECUTING":
            names = ["G1"] + (["G2"] if candidate["risk"] in ("R2", "R3") else [])
            for name in names:
                g = candidate["gates"][name]
                require(g["status"] == "PASS" and g["reason"], name + " required before execution")
        if target == "COMPLETED":
            require(not issues(root, candidate, artifact), "quality gates not satisfied")
        atomic_json(path, candidate)
    return candidate


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", required=True)
    p.add_argument("--artifact")
    sub = p.add_subparsers(dest="action", required=True)
    init = sub.add_parser("init")
    init.add_argument("task")
    init.add_argument("kind", choices=("inquiry", "feature", "bugfix", "porting", "optimization"))
    init.add_argument("risk", choices=("R0", "R1", "R2", "R3"))
    sub.add_parser("context")
    show = sub.add_parser("show")
    show.add_argument("task")
    change = sub.add_parser("update")
    change.add_argument("task")
    change.add_argument("file")
    change.add_argument("--expect", required=True)
    a = p.parse_args()
    try:
        root = root_path(a.root)
        if a.action == "context":
            print(json.dumps(context(root, a.artifact), ensure_ascii=False))
            return 0
        path = state_path(root, a.task)
        if a.action == "init":
            initialize(root, a.task, a.kind, a.risk, a.artifact)
        elif a.action == "update":
            update(root, a.task, read("state", a.file), a.expect, a.artifact)
        with lock(path):
            print(json.dumps({"sha256": digest(path), "state": read("state", path)}, ensure_ascii=False))
        return 0
    except (ValueError, OSError, RuntimeError, subprocess.SubprocessError) as e:
        print(f"BLOCKED: {type(e).__name__}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
