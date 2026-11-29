from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = "embedded-mode investigate architect implement review verify deliver reflect".split()
FLOWS = "feature bugfix porting optimization".split()


def main():
    for name in SKILLS:
        text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
        assert text.startswith(f"---\nname: {name}\ndescription: "), name
        assert "\n---\n" in text, name
    for name in FLOWS:
        text = (ROOT / "playbooks" / f"{name}.md").read_text(encoding="utf-8")
        refs = next(line for line in text.splitlines() if line.startswith("Skills: "))[8:].split(" → ")
        assert all(ref in SKILLS for ref in refs), name
    for path in ["README.md", "VERSION", "profiles/beacon.md", "profiles/communication-module.md", "templates/AGENTS.md", "templates/task.md", "templates/test-report.md", "tools/project.example.json", "tools/run.py"]:
        assert (ROOT / path).is_file(), path
    print("PASS: 8 skill headers, 4 playbook references and required files")


if __name__ == "__main__":
    main()
