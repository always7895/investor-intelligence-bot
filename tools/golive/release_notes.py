#!/usr/bin/env python3
"""GitHub release notes in Chinese and English: a hand-written summary plus the commit subjects since the last tag.
Nothing is written when a line holds a private path, an e-mail address, a workers.dev address or a secret."""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from security_check import scan_text

PRIVATE = {
    "private path": re.compile(r"(?i)(?<![a-z])[a-z]:[\\/](?!/)|\\\\[\w.-]+\\|(?<![\w.:/])/(?:home|users)/"),
    "e-mail address": re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}"),
    "workers.dev address": re.compile(r"(?i)\.workers\.dev\b"),
}
GROUPS = {"feat": "新功能 / New", "fix": "修正 / Fixed", "perf": "更快 / Faster", "other": "其他 / Other"}
UPKEEP = {"test", "tests", "chore", "docs", "refactor", "style", "ci", "wip"}


def private(text):
    return [rule for rule, pattern in PRIVATE.items() if pattern.search(text)] + (["secret"] if scan_text("", text) else [])


def bilingual(summary):
    chinese = re.compile(r"[\u4e00-\u9fff]")
    lines = summary.splitlines()
    return any(chinese.search(line) for line in lines) and any(not chinese.search(line) and len(re.findall(r"[A-Za-z]{2,}", line)) > 2 for line in lines)


def commits(repo, rev):
    def git(*args):
        return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, check=True, encoding="utf-8").stdout
    # rev^: the notes stay the same after the new tag sits on rev itself
    tag = git("describe", "--tags", "--abbrev=0", "--match", "v*", rev + "^").strip()
    return tag, [line.split("\t", 1) for line in git("log", "--no-merges", "--format=%h%x09%s", f"{tag}..{rev}").splitlines()]


def notes(summary, tag, log):
    found, upkeep = {group: [] for group in GROUPS}, 0
    for _, subject in log:
        match = re.fullmatch(r"([\w -]{2,24})(?:\([^)]*\))?!?: (.+)", subject)
        kind = match[1].lower() if match else "wip"
        if UPKEEP.intersection(kind.split()):
            upkeep += 1
        else:
            found[kind if kind in GROUPS else "other"].append(match[2] if kind in GROUPS else subject)
    parts = [summary.strip(), f"## {tag} 之後的變更 / Changes since {tag}"]
    parts += [f"### {title}\n\n" + "\n".join(f"- {text}" for text in found[group]) for group, title in GROUPS.items() if found[group]]
    if upkeep:
        parts.append(f"另有 {upkeep} 筆測試與整理。/ {upkeep} more commits for tests and upkeep.")
    return "\n\n".join(parts) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("summary", type=Path, help="Markdown, written by hand: what changed for the user, once in Chinese and once in English")
    parser.add_argument("--out", type=Path, required=True, help="notes file for gh release create --notes-file")
    parser.add_argument("--rev", default="HEAD", help="released commit")
    parser.add_argument("--repo", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    try:
        summary = args.summary.read_text(encoding="utf-8-sig")
        tag, log = commits(args.repo, args.rev)
    except (OSError, UnicodeError) as error:
        print(f"RELEASE NOTES REFUSED {type(error).__name__}: summary file unreadable", file=sys.stderr)
        return 1
    except subprocess.CalledProcessError:
        print("RELEASE NOTES REFUSED no v* tag before this commit, or git failed", file=sys.stderr)
        return 1
    lines = [(f"summary line {number}", text) for number, text in enumerate(summary.splitlines(), 1)] + [(f"commit {commit}", subject) for commit, subject in log]
    # the place is printed, never the text itself
    problems = [f"{place}: {rule}" for place, text in lines for rule in private(text)]
    if not bilingual(summary):
        problems.append("summary: needs one part in Chinese and one in English")
    if problems:
        print("RELEASE NOTES REFUSED\n" + "\n".join(problems), file=sys.stderr)
        return 1
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(notes(summary, tag, log), encoding="utf-8", newline="\n")
    print(f"RELEASE NOTES OK {args.out} commits={len(log)} since={tag}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
