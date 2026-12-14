"""Local checks for this exact private build. Use only known-good files."""
from pathlib import Path
from hashlib import sha256
import subprocess, json, zipfile, runpy, re
root = Path(__file__).resolve().parents[1]
def read(rel):
    p=(root/rel).resolve()
    assert p.is_relative_to(root)
    return p.read_bytes()
def load(rel):
    return json.loads(read(rel))
items=read('SHA256SUMS.txt').decode().splitlines()
for line in items:
    digest,path=line.split("  ",1)
    assert sha256(read(path)).hexdigest()==digest,path
tracked = set(subprocess.check_output(["git", "ls-files", "-z"], cwd=root).decode().split("\0")[:-1])
assert {line.split("  ",1)[1] for line in items} == tracked - {"SHA256SUMS.txt"}
for path in root.glob('*.md'):
    for url in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf8')):
        assert url.startswith('https://') or (root/url).exists(),url
m=load('evaluation/manifest.json')
for ref in m['refs'].values():
    assert sha256(read("evaluation/"+ref["description"])).hexdigest()==ref["sha256"]
check=runpy.run_path(str(root/'skills/friday-studio/scripts/tool.py'))['main']
assert check(m)==load('evaluation/trace.json')[-1]['result']
assert not check(load('evaluation/blocked.json'))['eligible']
archives=[root/p for p in tracked if p.endswith(".zip")]
assert len(archives)==18
for zfile in archives:
    with zipfile.ZipFile(zfile) as z:
        assert z.testzip() is None and len(set(z.namelist()))==len(z.namelist())
        combined=zfile.parent.name=="plugins"
        assert sum(n.endswith('/SKILL.md') for n in z.namelist())==(16 if combined else 1)
        if combined:
            manifest='plugin.json' if zfile.name.startswith('openai') else '.claude-plugin/plugin.json'
            plugin=json.loads(z.read(manifest))
            assert plugin["version"]=="2.0.0" and plugin["name"]=="friday-studio-suite"
            assert plugin["description"] and set(z.namelist())=={manifest} | {p for p in tracked if p.startswith("skills/")}
        for n in z.namelist():
            assert '..' not in n and not n.startswith('/') and '\\' not in n
            if not combined or n!=manifest:
                assert z.read(n)==read(n if combined else 'skills/'+n)
print(len(items),'hashes checked,',len(archives),'archives matched,',len(m['refs']),'artifact references verified')
