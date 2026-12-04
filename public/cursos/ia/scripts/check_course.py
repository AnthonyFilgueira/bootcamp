#!/usr/bin/env python3
"""Static integrity checks for the INNODIT AI course package."""
from __future__ import annotations
import ast, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
errors = []
def require(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)

course_path = ROOT / "course.json"
course = json.loads(course_path.read_text(encoding="utf-8"))
modules = course.get("modules", [])
lessons = [lesson for module in modules for lesson in module.get("lessons", [])]
require(len(modules) == 16, f"Expected 16 modules, found {len(modules)}")
require(len(lessons) == 32, f"Expected 32 lessons, found {len(lessons)}")
ids = [lesson.get("id") for lesson in lessons]
require(len(ids) == len(set(ids)), "Lesson IDs must be unique")
for lesson in lessons:
    for key in ("title", "narration", "visual", "code"):
        require(bool(lesson.get(key)), f"{lesson.get('id')}: missing {key}")

for path in (ROOT / "labs").glob("*.py"):
    try:
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except SyntaxError as exc:
        errors.append(f"Python syntax error in {path.name}: {exc}")

for path in (ROOT / "scripts").glob("*.py"):
    try:
        ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except SyntaxError as exc:
        errors.append(f"Python syntax error in {path.name}: {exc}")

index = (ROOT / "index.html").read_text(encoding="utf-8")
for asset in re.findall(r'(?:src|href)="(\./[^"]+)"', index):
    if asset.startswith("./#"):
        continue
    target = (ROOT / asset[2:].split("#", 1)[0])
    require(target.exists(), f"Broken local reference in index.html: {asset}")

for page in ("evaluation.html", "report.html", "certificate.html", "verify.html"):
    require((ROOT / page).exists(), f"Missing page: {page}")
print(f"Modules: {len(modules)} | Lessons: {len(lessons)}")
if errors:
    print("\n".join("FAIL: " + item for item in errors), file=sys.stderr)
    raise SystemExit(1)
print("PASS: course JSON, unique IDs, required lesson fields, Python syntax and local index references.")
