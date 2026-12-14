"""Verify staged release paths using their working tree contents."""
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile

import jsonschema

root = Path(__file__).resolve().parents[1]
assert Path.cwd() == root and __debug__
paths = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")[:-1]
files = [Path(p) for p in paths if p != "SHA256SUMS.txt"]
if sys.argv[1:] == ["--refresh"]:
    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.as_posix()}\n" for p in files]
    Path("SHA256SUMS.txt").write_bytes("".join(lines).encode())

def load(path):
    return json.loads(Path(path).read_bytes())

for path in files:
    if path.suffix == ".md":
        for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf8")):
            assert link.startswith("https://") or (path.parent / link).exists(), (path, link)

schema = load("orchestration/manifest.schema.json")
master = Path("skills/friday-studio")
assert schema == load(master / "references/manifest.schema.json")
for fixture in ["orchestration/template.json", "evaluation/manifest.json",
                "evaluation/blocked.json", master / "examples/input.json"]:
    jsonschema.validate(load(fixture), schema)

skills = sorted(Path("skills").glob("*/SKILL.md"))
assert len(skills) == 16
for entry in skills:
    folder = entry.parent
    name = folder.name
    header = entry.read_text(encoding="utf8").split("---", 2)[1]
    assert f"name: {name}" in header.splitlines() and re.search(r"^description: .+", header, re.M)
    assert list((folder / "references").glob("*.md"))
    tool = folder / "scripts/tool.py"
    for node in ast.walk(ast.parse(tool.read_bytes())):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            modules = [node.module] if isinstance(node, ast.ImportFrom) else [a.name for a in node.names]
            assert all(m.split(".")[0] in sys.stdlib_module_names for m in modules)
    result = subprocess.check_output([sys.executable, "-I", "-B", str(tool)],
                                     input=(folder / "examples/input.json").read_bytes(), timeout=10)
    assert json.loads(result) == load(f"tests/sample-outputs/{name}.json"), name
    with zipfile.ZipFile(f"claude-skills/{name}.zip") as archive:
        assert set(archive.namelist()) == {p.relative_to("skills").as_posix() for p in files if folder in p.parents}

print("16 skill structures, examples, imports, schema fixtures and local links passed", flush=True)
for suite in ["master", "business", "creative_test", "media", "verify_export"]:
    subprocess.run([sys.executable, "-I", "-B", f"tests/{suite}.py"], check=True)
