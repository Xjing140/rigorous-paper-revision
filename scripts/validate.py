#!/usr/bin/env python3
"""Structural package validation only; not model evaluation or a privacy guarantee."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
required = ["SKILL.md", "README.md", "README.zh-CN.md", "CHANGELOG.md",
            "CONTRIBUTING.md", "SECURITY.md", ".gitignore", ".github/workflows/validate.yml",
            "references/scope-and-stop.md", "references/decision-ledger-template.md",
            "evaluation/EVALUATION_PROTOCOL.md", "evaluation/REGRESSION_TESTS.md"]
for name in required:
    if not (ROOT / name).is_file():
        errors.append(f"Missing required file: {name}")

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8") if (ROOT / "SKILL.md").is_file() else ""
front = re.match(r"\A---\n(.*?)\n---\n", skill, re.S)
if not front:
    errors.append("Missing SKILL.md frontmatter")
else:
    name = re.search(r"^name:\s*(.+)$", front.group(1), re.M)
    desc = re.search(r"^description:\s*(.+)$", front.group(1), re.M)
    if not name or name.group(1).strip() != "rigorous-paper-revision":
        errors.append("Unexpected skill name")
    if not desc or not 1 <= len(desc.group(1).strip()) <= 1024:
        errors.append("Missing or overly long description")
for p in sorted(set(re.findall(r"`((?:references|evaluation)/[a-zA-Z0-9_.-]+\.md)`", skill))):
    if not (ROOT / p).is_file():
        errors.append(f"Missing skill reference: {p}")

reg = ROOT / "evaluation/REGRESSION_TESTS.md"
ids = re.findall(r"^### (T\d{2})\b", reg.read_text(encoding="utf-8"), re.M) if reg.is_file() else []
expected = [f"T{i:02}" for i in range(1, 44)]
if ids != expected:
    errors.append(f"Expected ordered unique T01–T43; found {ids}")

excluded = {".pdf", ".docx", ".doc", ".tex", ".bib", ".zip", ".7z", ".rar", ".xlsx", ".csv", ".mat", ".h5", ".pkl", ".pem", ".key"}
for p in ROOT.rglob("*"):
    rel = p.relative_to(ROOT)
    if ".git" in rel.parts or "__pycache__" in rel.parts or ".venv" in rel.parts:
        continue
    if p.is_file() and (p.suffix.lower() in excluded or p.name == ".env" or p.name.startswith(".env.")):
        errors.append(f"Unexpected research/credential artifact: {rel}")
    if p.is_file() and p.suffix == ".md":
        for target in re.findall(r"(?<!!)\[[^\]\n]+\]\(([^\s)]+)\)", p.read_text(encoding="utf-8")):
            target = target.split("#", 1)[0]
            if target and not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) and not (p.parent / target).exists():
                errors.append(f"Broken relative link in {rel}: {target}")

if errors:
    print("FAIL: structural validation")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)
print(f"PASS: required files, skill metadata, reference paths, {len(ids)} scenario IDs, relative Markdown links, and artifact exclusions.")
print("No model regression tests have been executed by this script.")
