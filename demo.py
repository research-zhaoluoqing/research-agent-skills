"""Run a bundled example or a user-supplied JSON file."""
from pathlib import Path
import subprocess
import sys

skills = Path(__file__).resolve().parent / "skills"
catalog = {p.name: p for p in skills.iterdir()
           if p.is_dir() and not p.is_symlink() and (p / "SKILL.md").is_file()}

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("\n".join(sorted(catalog)))
        sys.exit(0)
    if len(sys.argv) not in (2, 3) or sys.argv[1] not in catalog:
        sys.exit("Usage: python demo.py SKILL [INPUT.json]")
    folder = catalog[sys.argv[1]]
    source = Path(sys.argv[2]) if len(sys.argv) == 3 else folder / "example.json"
    with source.open("rb") as stream:
        sys.exit(subprocess.run([sys.executable, "-I", "-B", "-X", "utf8",
                                 folder / "scripts/run.py"], stdin=stream).returncode)
