from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
files = sorted(root.glob("skills/*/SKILL.md"))
assert files, "No skills found"
for p in files:
    raw = p.read_text(encoding="utf-8")
    parts = raw.split("---\n", 2)
    assert len(parts) == 3 and not parts[0], p
    name = re.search(r"^name: (.+)$", parts[1], re.M).group(1)
    desc = re.search(r'^description: "(.+)"$', parts[1], re.M).group(1)
    assert name == p.parent.name and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 64, p
    assert 0 < len(desc) <= 1024, p
    assert all(x in parts[2] for x in ("## Workflow", "## Deliverable", "## Acceptance checks")), p
    print("PASS", name)
print(f"{len(files)} skills passed structural checks")
