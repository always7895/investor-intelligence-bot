"""v19.5.0 SEC: the pinned packages stay at or above the first version without a known vulnerability."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# First fixed version of every advisory OSV listed on 2026-12-23. Raise a floor when a newer advisory needs it.
PYTHON_FLOORS = {"certifi": "2026.10.18", "pillow": "13.0.0", "soupsieve": "4.0.0", "urllib3": "2.8.0"}
NPM_FLOORS = {
    "@vitest/mocker": "4.1.12",
    "semver": "7.8.6",
    "sharp": "0.35.5",
    "source-map-js": "1.2.2",
    "undici": "7.30.1",
    "vite": "8.3.7",
    "ws": "8.23.0",
}


def version(text):
    return tuple(int(part) for part in re.findall(r"\d+", text)[:3])


def python_pins(name):
    return dict(re.findall(r"^([\w.-]+)==(\S+)", (ROOT / name).read_text("utf-8"), re.M))


def test_python_lock_has_no_known_vulnerable_version():
    locked = python_pins("requirements-ci.txt")
    old = {name: locked[name] for name, floor in PYTHON_FLOORS.items() if version(locked[name]) < version(floor)}
    assert not old


def test_python_lock_matches_the_direct_pins_and_hashes_every_wheel():
    locked = python_pins("requirements-ci.txt")
    direct = python_pins("requirements-ci.in")
    assert direct and {name: locked.get(name) for name in direct} == direct
    lines = [line for line in (ROOT / "requirements-ci.txt").read_text("utf-8").splitlines() if "==" in line]
    assert all(re.fullmatch(r"\S+==\S+ --hash=sha256:[0-9a-f]{64}", line) for line in lines)


def test_npm_lock_has_no_known_vulnerable_version_and_only_registry_packages():
    packages = json.loads((ROOT / "cloud/package-lock.json").read_text("utf-8"))["packages"]
    seen = set()
    for path, entry in packages.items():
        if not path:
            continue
        assert entry["resolved"].startswith("https://registry.npmjs.org/"), path
        assert entry["integrity"].startswith("sha512-"), path
        name = path.split("node_modules/")[-1]
        if name in NPM_FLOORS:
            seen.add(name)
            assert version(entry["version"]) >= version(NPM_FLOORS[name]), (path, entry["version"])
    assert seen == set(NPM_FLOORS)
