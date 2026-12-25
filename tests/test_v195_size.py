"""Production code must not grow unnoticed, and nobody may squeeze readable code to fit a limit.

v19.5.0: tests are no longer counted. The old limit covered them, so guards against old bugs had been deleted to save bytes.
"""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE = {".py", ".ts", ".js", ".mjs", ".ps1"}
MAX_BYTES, MAX_FILES = 1_905_000, 75  # v19.5.3: 15 kB more for 6-domain hardening across Worker, collectors, monitoring and ops scripts


def tracked():
    try:
        names = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True, encoding="utf-8", stderr=subprocess.DEVNULL).splitlines()
    except (OSError, subprocess.CalledProcessError):
        names = []
    skip = {"node_modules", "dist", ".wrangler", "__pycache__"}
    names = names or [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file() and not skip & set(p.parts)]
    return [ROOT / n for n in names if Path(n).suffix in CODE and (ROOT / n).is_file()]


def test_production_code_stays_within_its_budget():
    code = [p for p in tracked() if not p.relative_to(ROOT).as_posix().startswith(("tests/", "cloud/test/", "cloud/vitest"))]
    assert sum(p.stat().st_size for p in code) <= MAX_BYTES and len(code) <= MAX_FILES


def test_no_new_code_golf():
    texts = {p: p.read_text("utf-8") for p in tracked() if p.suffix == ".py" and p != Path(__file__).resolve()}
    scripts = "".join(t for p, t in texts.items() if p.parent.name == "scripts")
    assert not [p.name for p, t in texts.items() if "b85" + "decode" in t]  # packed code or data
    assert scripts.count(")[-1]") <= 230 and scripts.count(".__setitem__(") <= 90
    assert sum(len(re.findall(r"\)\s*\[-\d+\]", t)) for t in texts.values()) <= 360
