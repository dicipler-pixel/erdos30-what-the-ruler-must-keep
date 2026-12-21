# SCRIPT: test_rule_through_l.py
"""R12 controls, run both directly and through the merged trusted-base runner."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[3]
RULE = ROOT / "tools/checks/rules/rule_through_l.py"
LIB = ROOT / "tools/checks/rules/_lib.py"
RUNNER = ROOT / "tools/checks/run_rules.sh"
PASS = "R12 claim-matches-receipt PASS"


def git(repo, *args):
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)


def commit(repo, message):
    git(repo, "add", "-A")
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "-qm", message)


def case(work, label, files, want, marker):
    """Build a trusted base containing R12, then judge a synthetic head."""
    repo = work / label
    rules = repo / "tools/checks/rules"
    rules.mkdir(parents=True)
    shutil.copy2(RULE, rules / RULE.name)
    shutil.copy2(LIB, rules / LIB.name)
    git(repo, "init", "-q")
    commit(repo, "trusted base")
    git(repo, "tag", "base")
    for name, text in files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    commit(repo, "candidate")
    (work / f"{label}-runner-temp").mkdir()
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    direct = subprocess.run([sys.executable, str(RULE), "base", "HEAD"], cwd=repo,
                            env=env, capture_output=True, text=True)
    through_runner = subprocess.run(
        ["bash", str(RUNNER), "base", "HEAD"], cwd=repo,
        env={**env, "PR_BODY": "", "RUNNER_TEMP": str(work / f"{label}-runner-temp")},
        capture_output=True, text=True)
    for result in (direct, through_runner):
        assert result.returncode == want and marker in result.stdout, (label, result)
        assert "Traceback" not in result.stderr, (label, result)


def receipt(value):
    return f'{{"L":{value},"min":12}}\n'


with TemporaryDirectory() as d:
    work = Path(d)
    case(work, "mixed-types", {
        "submissions/sample/receipt.jsonl": receipt(48) + '{"L":"49","min":13}\n',
    }, 1, "submissions/sample/receipt.jsonl:2")
    case(work, "integer-rows", {
        "submissions/sample/receipt.jsonl": receipt(48) + receipt(49),
    }, 0, PASS)
    case(work, "current-stale", {
        "submissions/sample/receipt.jsonl": receipt(48),
        "submissions/sample/README.md": "The staircase is exact through L = 22.\n",
    }, 1, "says exact through L = 22")
    case(work, "mixed-time-stale", {
        "submissions/sample/receipt.jsonl": receipt(48),
        "submissions/sample/README.md":
            "The old record was 18, but the staircase is now exact through L = 22.\n",
    }, 1, "says exact through L = 22")
    case(work, "mixed-time-current", {
        "submissions/sample/receipt.jsonl": receipt(48),
        "submissions/sample/README.md":
            "The old record was 18, but the staircase is now exact through L = 48.\n",
    }, 0, PASS)
    case(work, "historical-only", {
        "submissions/sample/receipt.jsonl": receipt(48),
        "submissions/sample/README.md": "The old staircase was exact through L = 22.\n",
    }, 0, PASS)
    case(work, "dated-historical", {
        "submissions/sample/receipt.jsonl": receipt(48),
        "submissions/sample/README.md":
            "As of 2026-12-01, the staircase was exact through L = 22.\n",
    }, 0, PASS)
    case(work, "own-receipt-22", {
        "submissions/sample/receipt.jsonl": receipt(22),
        "submissions/other/receipt.jsonl": receipt(48),
        "submissions/sample/README.md": "The staircase is exact through L = 22.\n",
    }, 0, PASS)
    case(work, "9eac104-stale-22-vs-47", {
        "submissions/sample/receipt.jsonl": receipt(47),
        "OPEN_PROBLEMS.md":
            "The staircase is exact through L = 22 (`archive/atlas-labelled-integer-floor-dot`).\n",
    }, 1, "the largest receipt reaches L = 47")
    case(work, "5e736f9-stale-22-vs-48", {
        "submissions/sample/receipt.jsonl": receipt(48),
        "OPEN_PROBLEMS.md":
            "The staircase is exact through L = 22 (`archive/atlas-labelled-integer-floor-dot`).\n",
    }, 1, "the largest receipt reaches L = 48")
    case(work, "f709be5-current-48", {
        "submissions/claude-labelled-staircase-beyond-26/receipt.jsonl": receipt(48),
        "OPEN_PROBLEMS.md":
            "The staircase is exact through L = 48 "
            "(`submissions/claude-labelled-staircase-beyond-26`): 8 gaps through L = 28 "
            "(earlier record: `archive/atlas-labelled-integer-floor-dot`, through L = 26).\n",
    }, 0, PASS)
    case(work, "readme-grade-too-high", {
        "submissions/sample/receipt.jsonl": receipt(48),
        "submissions/sample/README.md": "This proves every step through L = 49.\n",
    }, 1, "grades every step through L = 49")
    case(work, "readme-grade-historical", {
        "submissions/sample/receipt.jsonl": receipt(48),
        "submissions/sample/README.md": "Earlier, this proved every step through L = 49.\n",
    }, 0, PASS)
print("PASS test_rule_through_l.py (13 direct + 13 trusted-runner controls)")
