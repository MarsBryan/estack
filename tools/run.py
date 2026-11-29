import argparse
import json
import subprocess
import sys
from pathlib import Path


def main():
    if "--root" in sys.argv[1:] or any(a.startswith("--root=") for a in sys.argv[1:]):
        from runner import main as contract_main
        return contract_main()
    p = argparse.ArgumentParser(description="Run a project-defined engineering command")
    p.add_argument("--config", required=True, type=Path)
    p.add_argument("action", choices=["build", "flash", "test"])
    p.add_argument("--allow-flash", action="store_true")
    a = p.parse_args()
    if a.action == "flash" and not a.allow_flash:
        p.error("flash requires explicit --allow-flash")
    try:
        config = json.loads(a.config.read_text(encoding="utf-8"))
        cmd = config["commands"][a.action]
        if not isinstance(cmd, list) or not cmd or not all(isinstance(x, str) and x for x in cmd):
            raise ValueError("configure a nonempty argv list for this action")
        cwd = (a.config.resolve().parent / config.get("cwd", ".")).resolve()
        print(f"cwd={cwd} argv={cmd!r}", flush=True)
        return subprocess.run(cmd, cwd=cwd, shell=False).returncode
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"BLOCKED: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
