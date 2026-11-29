"""Register immutable evidence observations; does not certify their truth."""
import argparse
import sys
import subprocess
from common import atomic_json, confined, context, ident, read, require, root_path, valid


def evidence_path(root, eid):
    return confined(root, f".estack/evidence/{ident(eid)}.json")


def check_refs(root, observation):
    for ref in observation["refs"]:
        require(confined(root, ref).is_file(), "evidence reference missing")


def collect(root, observation, artifact=None):
    valid("evidence", observation)
    require(observation["context"] == context(root, artifact), "evidence context mismatch")
    check_refs(root, observation)
    path = evidence_path(root, observation["id"])
    atomic_json(path, observation, create=True)
    return path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", required=True)
    p.add_argument("file")
    p.add_argument("--artifact")
    a = p.parse_args()
    try:
        root = root_path(a.root)
        print(collect(root, read("evidence", a.file), a.artifact))
        return 0
    except (ValueError, OSError, RuntimeError, subprocess.SubprocessError) as e:
        print(f"BLOCKED: {type(e).__name__}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
