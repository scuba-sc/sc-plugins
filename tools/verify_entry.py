#!/usr/bin/env python3
"""Check every plugins/<id>/entry.toml: required fields, formats, folder name, and the src submodule commit."""
import json
import pathlib
import re
import subprocess
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCHEMA = json.loads((ROOT / "schema" / "entry.schema.json").read_text(encoding="utf-8"))


def check_field(name, value, spec):
    if "enum" in spec:
        return value in spec["enum"]
    if spec.get("type") == "array":
        return isinstance(value, list) and len(value) >= spec.get("minItems", 0) and all(isinstance(v, str) for v in value)
    if not isinstance(value, str):
        return False
    if "pattern" in spec and not re.fullmatch(spec["pattern"], value):
        return False
    return spec.get("minLength", 0) <= len(value) <= spec.get("maxLength", 10**6)


def submodule_commit(path):
    out = subprocess.run(["git", "ls-files", "--stage", "--", path.as_posix()], cwd=ROOT, capture_output=True, text=True)
    parts = out.stdout.split()
    return parts[1] if len(parts) >= 2 and parts[0] == "160000" else None


def verify(folder):
    errors = []
    entry_file = folder / "entry.toml"
    if not entry_file.is_file():
        return [f"{folder.name}: missing entry.toml"]
    entry = tomllib.loads(entry_file.read_text(encoding="utf-8"))
    props = SCHEMA["properties"]
    for key in SCHEMA["required"]:
        if key not in entry:
            errors.append(f"{folder.name}: missing {key}")
    for key, value in entry.items():
        if key not in props:
            errors.append(f"{folder.name}: unknown key {key}")
        elif not check_field(key, value, props[key]):
            errors.append(f"{folder.name}: bad {key}")
    if entry.get("id") != folder.name:
        errors.append(f"{folder.name}: id must equal the folder name")
    if entry.get("review") in ("first-party", "reviewed") and entry.get("reviewed_commit") != entry.get("commit"):
        errors.append(f"{folder.name}: reviewed_commit must equal commit for a listed entry")
    if not (folder / "README.md").is_file():
        errors.append(f"{folder.name}: missing README.md")
    pinned = submodule_commit(folder.relative_to(ROOT) / "src")
    if pinned is None:
        errors.append(f"{folder.name}: src is not a submodule")
    elif pinned != entry.get("commit"):
        errors.append(f"{folder.name}: src submodule is at {pinned}, entry says {entry.get('commit')}")
    return errors


def main():
    folders = sorted(p for p in (ROOT / "plugins").iterdir() if p.is_dir())
    errors = [e for f in folders for e in verify(f)]
    for e in errors:
        print("FAIL", e)
    print(f"{len(folders)} entries, {len(errors)} problem(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
