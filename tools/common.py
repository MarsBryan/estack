"""Shared execution primitives; paths are confined, commands are trusted input."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from contextlib import contextmanager

from validate import errors, load_data
from yaml import YAMLError


def require(condition, message):
    if not condition:
        raise ValueError(message)


def root_path(root):
    root = Path(root).resolve(strict=True)
    require(root.is_dir(), "project root must be a directory")
    require(git(root, "rev-parse", "--show-prefix") == b"\n", "select Git project root")
    return root


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.DEVNULL)


def confined(root, relative):
    p = Path(relative)
    require(not p.is_absolute() and ".." not in p.parts, "path must be project-relative")
    target = root / p
    for part in [target, *target.parents]:
        if part == root:
            break
        require(not part.is_symlink(), "symlink path rejected")
    require(target.resolve().is_relative_to(root), "path escapes project")
    return target


def ident(value):
    require(isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", value), "invalid ID")
    return value


def valid(kind, value):
    failures = errors(kind, value)
    require(not failures, "invalid " + kind + (": " + failures[0].json_path if failures else ""))
    return value


def read(kind, path):
    try:
        return valid(kind, load_data(kind, path))
    except YAMLError as exc:
        raise ValueError("invalid YAML") from exc


def project(root):
    return read("project", confined(root, ".estack/project.yaml"))


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            h.update(block)
    return h.hexdigest()


def context(root, artifact=None):
    config = confined(root, ".estack/project.yaml")
    p = project(root)
    h = hashlib.sha256()
    names = sorted(set(git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard").split(b"\0")))
    for raw in names:
        if not raw or raw == b".estack" or raw.startswith(b".estack/"):
            continue
        path = confined(root, os.fsdecode(raw))
        require(not path.exists() or path.is_file(), "unsupported worktree entry")
        value = digest(path) if path.is_file() else "deleted"
        h.update(raw + b"\0" + value.encode() + b"\0")
    return {"git_commit": git(root, "rev-parse", "HEAD").decode().strip(),
            "worktree_sha256": h.hexdigest(), "config_sha256": digest(config),
            "board": p["platform"]["board"],
            "artifact_sha256": digest(confined(root, artifact)) if artifact else None}


@contextmanager
def lock(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    marker = path.with_name(path.name + ".lock")
    fd = os.open(marker, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(fd)
    try:
        yield
    finally:
        marker.unlink()


def atomic_json(path, value, create=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=".tmp-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(value, f, ensure_ascii=False, indent=2)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
        if create:
            os.link(name, path)  # fail if destination exists
        else:
            os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)
