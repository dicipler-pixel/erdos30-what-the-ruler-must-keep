# SCRIPT: test_folder_manifest_unicode.py
"""R13 controls, run both directly and through the merged trusted-base runner."""
from hashlib import sha256
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[3]
RULE = ROOT / "tools/checks/rules/rule_folder_manifest.py"
LIB = ROOT / "tools/checks/rules/_lib.py"
RUNNER = ROOT / "tools/checks/run_rules.sh"
PASS = "R13 folder-manifest PASS"


def git(repo, *args):
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)


def commit(repo, message):
    git(repo, "add", "-A")
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "-qm", message)


def manifest(files):
    return "".join(f"{sha256(text.encode()).hexdigest()}  {name}\n"
                   for name, text in sorted(files.items()))


def case(work, label, base_files, head_files, want, marker):
    """Build a trusted base containing R13, then judge a synthetic head."""
    repo = work / label
    rules = repo / "tools/checks/rules"
    rules.mkdir(parents=True)
    shutil.copy2(RULE, rules / RULE.name)
    shutil.copy2(LIB, rules / LIB.name)
    git(repo, "init", "-q")
    for name, text in base_files.items():
        path = repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    commit(repo, "trusted base")
    git(repo, "tag", "base")
    for name, text in head_files.items():
        path = repo / name
        if text is None:
            path.unlink()
        else:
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


README = "A result.\n"
RECEIPT = '{"L":48,"min":12}\n'
BASE = {
    "submissions/sample/README.md": README,
    "submissions/sample/receipt.jsonl": RECEIPT,
    "submissions/sample/SHA256SUMS": manifest({"README.md": README, "receipt.jsonl": RECEIPT}),
}

with TemporaryDirectory() as d:
    work = Path(d)
    case(work, "unicode-missing", {}, {
        "submissions/café/README.md": README,
    }, 1, "submissions/café/ has no SHA256SUMS")
    case(work, "unicode-present-names-only", {}, {
        "submissions/café/README.md": README,
        "submissions/café/SHA256SUMS": "0" * 64 + "  README.md\n",
    }, 0, PASS)
    case(work, "new-incomplete", {}, {
        "submissions/sample/README.md": README,
        "submissions/sample/receipt.jsonl": RECEIPT,
        "submissions/sample/SHA256SUMS": manifest({"README.md": README}),
    }, 1, "does not list: receipt.jsonl")
    case(work, "new-split-nested", {}, {
        "submissions/sample/README.md": README,
        "submissions/sample/INTAKE-2.md": "followup\n",
        "submissions/sample/originals/a.txt": "original\n",
        "submissions/sample/illustrated_parts/part-00.txt": "part\n",
        "submissions/sample/SHA256SUMS": manifest({
            "README.md": README, "originals/a.txt": "original\n"}),
        "submissions/sample/SHA256SUMS.followup": manifest({
            "INTAKE-2.md": "followup\n", "illustrated_parts/part-00.txt": "part\n"}),
    }, 0, PASS)
    case(work, "missing-new-file", BASE, {
        "submissions/sample/extra.txt": "extra\n",
    }, 1, "added file(s) not listed: extra.txt")
    case(work, "valid-append", BASE, {
        "submissions/sample/extra.txt": "extra\n",
        "submissions/sample/SHA256SUMS": manifest({
            "README.md": README, "receipt.jsonl": RECEIPT, "extra.txt": "extra\n"}),
    }, 0, "grew by 1 file(s): extra.txt")
    case(work, "regeneration-drops-receipt", BASE, {
        "submissions/sample/extra.txt": "extra\n",
        "submissions/sample/SHA256SUMS": manifest({
            "README.md": README, "extra.txt": "extra\n"}),
    }, 1, "surviving file(s) lost effective head coverage: receipt.jsonl")
    case(work, "manifest-only-removal", BASE, {
        "submissions/sample/SHA256SUMS": manifest({"README.md": README}),
    }, 1, "surviving file(s) lost effective head coverage: receipt.jsonl")
    case(work, "coverage-moves-to-sidecar", BASE, {
        "submissions/sample/SHA256SUMS": None,
        "submissions/sample/SHA256SUMS.followup": manifest({
            "README.md": README, "receipt.jsonl": RECEIPT}),
    }, 0, PASS)
    case(work, "sidecar-loses-receipt", {
        **BASE,
        "submissions/sample/SHA256SUMS": manifest({"README.md": README}),
        "submissions/sample/SHA256SUMS.followup": manifest({"receipt.jsonl": RECEIPT}),
    }, {
        "submissions/sample/SHA256SUMS.followup": "",
    }, 1, "surviving file(s) lost effective head coverage: receipt.jsonl")
    case(work, "deleted-file-may-lose-line", BASE, {
        "submissions/sample/receipt.jsonl": None,
        "submissions/sample/SHA256SUMS": manifest({"README.md": README}),
    }, 0, PASS)
    case(work, "manifestless-folder-growth", {
        "submissions/sample/README.md": README,
    }, {
        "submissions/sample/extra.txt": "extra\n",
    }, 0, "grew by 1 file(s): extra.txt")
print("PASS test_folder_manifest_unicode.py (12 direct + 12 trusted-runner controls)")
