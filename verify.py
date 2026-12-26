"""Exercise all shipped commands using only synthetic data."""
import json
from pathlib import Path
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

root = Path(__file__).resolve().parent


def call(args, data="", code=0):
    p = subprocess.run([sys.executable, "-I", "-B", *args], cwd=root,
                       input=data, capture_output=True, text=True, timeout=30)
    if p.returncode != code:
        raise RuntimeError((args, p.stdout, p.stderr))
    return json.loads(p.stdout)


def verify(path):
    command = path / "scripts/run.py"
    skill = (path / "SKILL.md").read_text(encoding="utf8")
    if not skill.startswith("---\nname: " + path.name + "\ndescription: "):
        raise ValueError(path)
    demo = call(["demo.py", path.name])
    direct = call([command], (path / "example.json").read_text(encoding="utf8"))
    tests = call([command, "--self-test"])
    invalid = call([command], "[]", 2)
    if not demo or demo != direct or tests != {"passed": 3} or invalid != {"status": "UNKNOWN"}:
        raise ValueError(path)
    return path.name


if __name__ == "__main__":
    paths = sorted(p for p in (root / "skills").iterdir() if p.is_dir())
    if len(paths) != 23:
        raise ValueError("Incomplete skill set")
    with ThreadPoolExecutor(max_workers=3) as pool:
        for name in pool.map(verify, paths):
            print("PASS", name)
    print(f"{len(paths)} demos, {3*len(paths)} self-test cases, {len(paths)} invalid inputs passed.")
