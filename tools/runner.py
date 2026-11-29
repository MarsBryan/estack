"""Execute trusted project commands; record local output without claiming a gate PASS."""
import argparse
import os
import subprocess
import sys
from common import confined, ident, project, require, root_path


def execute(root, action, run_id, allow_run=False, allow_flash=False, timeout=120):
    require(action in ("build", "test", "flash"), "unknown action")
    require(allow_run, "explicit run authorization required")
    require(action != "flash" or allow_flash, "explicit flash authorization required")
    require(timeout > 0, "positive timeout required")
    p = project(root)
    require(p["estack"]["ref"] and p["project"]["name"] and p["platform"]["board"], "project not configured")
    cmd = p["tools"][action]
    require(cmd, "tool not configured")
    cwd = confined(root, p["tools"]["cwd"])
    require(cwd.is_dir(), "cwd unavailable")
    log = confined(root, f".estack/evidence/logs/{ident(run_id)}.log")
    log.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(log, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "wb") as out:
        try:
            result = subprocess.run(cmd, cwd=cwd, shell=False, stdin=subprocess.DEVNULL,
                                    stdout=out, stderr=subprocess.STDOUT, timeout=timeout)
            return result.returncode if result.returncode >= 0 else 128 - result.returncode, log
        except subprocess.TimeoutExpired:
            out.write(b"\nTIMEOUT\n")
            return 124, log
        except OSError:
            out.write(b"\nLAUNCH FAILED\n")
            return 2, log


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", required=True)
    p.add_argument("action", choices=("build", "test", "flash"))
    p.add_argument("--run-id", required=True)
    p.add_argument("--allow-run", action="store_true")
    p.add_argument("--allow-flash", action="store_true")
    p.add_argument("--timeout", type=int, default=120)
    a = p.parse_args()
    try:
        code, log = execute(root_path(a.root), a.action, a.run_id, a.allow_run, a.allow_flash, a.timeout)
        print(f"exit={code} log={log}; not gate approval")
        return code
    except (ValueError, OSError, RuntimeError, subprocess.SubprocessError) as e:
        print(f"BLOCKED: {type(e).__name__}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
