from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SKILLS = "embedded-mode investigate architect implement review verify deliver reflect".split()
FLOWS = "feature bugfix porting optimization".split()
DOMAINS = "beacon ble lorawan communication-module low-power rf".split()
GLOBAL = "coding concurrency testing".split()


def main():
    for name in SKILLS:
        text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
        assert text.startswith(f"---\nname: {name}\ndescription: "), name
        assert "\n---\n" in text, name
    for name in FLOWS:
        text = (ROOT / "playbooks" / f"{name}.md").read_text(encoding="utf-8")
        refs = next(line for line in text.splitlines() if line.startswith("Skills: "))[8:].split(" → ")
        assert all(ref in SKILLS for ref in refs), name
    required = ["README.md", "VERSION", "templates/AGENTS.md", "templates/task.md",
                "templates/project.yaml", "templates/state.json", "schemas/project.schema.json",
                "schemas/state.schema.json", "schemas/evidence.schema.json", "tools/validate.py",
                "requirements.txt", "tests/test_contracts.py", "docs/architecture/data-contracts.md", "tools/project.example.json", "tools/run.py",
                "knowledge/README.md", "docs/architecture/knowledge-management.md",
                "tests/knowledge-cases.md", "tools/state.py", "tools/gate.py", "tools/evidence.py",
                "tools/common.py", "tools/runner.py", "tests/test_execution.py",
                "docs/architecture/execution-layer.md"]
    required += [f"knowledge/global/{name}.md" for name in GLOBAL]
    required += [f"knowledge/domains/{name}/README.md" for name in DOMAINS]
    for path in required:
        assert (ROOT / path).is_file(), path
    assert not (ROOT / "profiles").exists(), "obsolete directory"
    assert {p.name for p in (ROOT / "templates").iterdir() if p.is_file()} == {"AGENTS.md", "project.yaml", "task.md", "state.json"}, "template set"
    active = [ROOT / "README.md", ROOT / "AGENTS.md"]
    for directory in ("skills", "playbooks", "templates", "knowledge", "tools"):
        active += [p for p in (ROOT / directory).rglob("*")
                   if p.is_file() and p.suffix in (".md", ".json", ".yaml", ".yml", ".py")
                   and p.resolve() != Path(__file__).resolve()]
    for path in active:
        text = path.read_text(encoding="utf-8")
        assert not re.search(r"(?i)(?:\bprofiles/|\bproduct profile\b|产品 profile\b)", text, re.IGNORECASE), f"obsolete reference: {path.relative_to(ROOT)}"
    print("PASS: 8 skill headers, 4 playbooks, 3 global topics, 6 domains, required files and migration references")


if __name__ == "__main__":
    main()
