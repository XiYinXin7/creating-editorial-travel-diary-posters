#!/usr/bin/env python3
from pathlib import Path
import re
import sys

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML is required to run this validator.")
    sys.exit(2)

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"

errors = []
warnings = []

if not SKILL.exists():
    errors.append("SKILL.md is missing.")
else:
    text = SKILL.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append("SKILL.md must start with valid YAML frontmatter.")
    else:
        try:
            meta = yaml.safe_load(m.group(1)) or {}
        except Exception as exc:
            errors.append(f"YAML parse failed: {exc}")
            meta = {}

        name = meta.get("name")
        description = meta.get("description")
        compatibility = meta.get("compatibility", "")

        if not isinstance(name, str) or not name:
            errors.append("Frontmatter 'name' is required.")
        else:
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
                errors.append("'name' must use lowercase letters, numbers, and single hyphens only.")
            if ROOT.name != name:
                errors.append(f"Folder name '{ROOT.name}' must match skill name '{name}'.")

        if not isinstance(description, str) or not description.strip():
            errors.append("Frontmatter 'description' is required.")
        elif len(description) > 1024:
            errors.append("'description' exceeds 1024 characters.")

        if compatibility and len(str(compatibility)) > 500:
            errors.append("'compatibility' exceeds 500 characters.")

        line_count = len(text.splitlines())
        if line_count > 500:
            warnings.append(f"SKILL.md has {line_count} lines; recommended maximum is 500.")

        for rel in [
            "references/style-dna.md",
            "references/qa-rubric.md",
            "examples/requests.md",
        ]:
            if rel in text and not (ROOT / rel).exists():
                errors.append(f"Referenced file is missing: {rel}")

print(f"Validating: {ROOT}")
for warning in warnings:
    print(f"WARNING: {warning}")
for error in errors:
    print(f"ERROR: {error}")

if errors:
    print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
    sys.exit(1)

print(f"PASS: 0 errors, {len(warnings)} warning(s)")
