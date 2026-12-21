# SCRIPT: test_check_pr_body.py
"""Run R17 directly and through the merged trusted-base runner from the repository root."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

script = Path(__file__).resolve().with_name("check_pr_body.py")
runner = script.with_name("run_rules.sh")
CASES = [
    ("bare Open Math", "Author: Open Math", 1),
    ("whitespace-only Open Math lane", "Author: Open Math   ", 1),
    ("valid lane", "Author: Open Math DeepSeek", 0),
    ("named author", "Author: Dot", 0),
    ("named author case", "author: sAmWiSe", 0),
    ("hyphenated lane", "Author: Open Math GPT-Codex", 0),
    ("mixed whitespace", "Author:\t Open\u00a0Math \t GPT-Codex  ", 0),
    ("BOM before valid author", "\ufeffAuthor: Open Math kimi-k2", 0),
    ("comment plus visible lane", "Author: Open Math <!-- note -->Kimi", 0),
    ("empty body", "", 1),
    ("BOM-only body", "\ufeff", 1),
    ("empty first line", "\nAuthor: Dot", 1),
    ("angle placeholder", "Author: Open Math <lane>", 1),
    ("spaced angle placeholder", "Author: Open Math < your-lane >", 1),
    ("square placeholder", "Author: Open Math [name]", 1),
    ("brace placeholder", "Author: Open Math {lane}", 1),
    ("bare placeholder", "Author: Open Math lane", 1),
    ("TODO placeholder", "Author: Open Math TODO", 1),
    ("HTML comment lane", "Author: Open Math <!-- lane -->", 1),
    ("unterminated HTML comment", "Author: Open Math <!-- lane", 1),
    ("zero-width lane", "Author: Open Math \u200b", 1),
    ("several zero-width lanes", "Author: Open Math \u200b\u2060\ufeff", 1),
    ("punctuation-only lane", "Author: Open Math ---", 1),
    ("unknown author", "Author: GPT", 1),
    ("extra words after named author", "Author: Dot lane", 1),
]

for label, body, expected in CASES:
    result = subprocess.run([sys.executable, str(script)], text=True,
                            env={**os.environ, "PR_BODY": body, "PYTHONDONTWRITEBYTECODE": "1"},
                            capture_output=True)
    assert result.returncode == expected, (label, result)
    assert result.stderr == "" and "Traceback" not in result.stderr, (label, result)
    if expected == 0:
        assert result.stdout == "R17 author-line PASS\n", (label, result)
    else:
        assert result.stdout.startswith("FAIL R17 author-line:") and "Fix:" in result.stdout, (label, result)
print(f"ok   {len(CASES)} direct controls, all without traceback")

with TemporaryDirectory() as d:
    root = Path(d)
    def git(*args):
        return subprocess.run(["git", *args], cwd=d, check=True, capture_output=True, text=True)
    git("init", "-q")
    target = root / "tools/checks/check_pr_body.py"
    target.parent.mkdir(parents=True)
    shutil.copy2(script, target)
    git("add", ".")
    git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "-qm", "trusted author checker")
    (root / "rt").mkdir()
    for label, body, expected in CASES:
        result = subprocess.run(["bash", str(runner), "HEAD", "HEAD"], cwd=d, text=True,
                                env={**os.environ, "PR_BODY": body, "RUNNER_TEMP": str(root / "rt"),
                                     "PYTHONDONTWRITEBYTECODE": "1"}, capture_output=True)
        output = result.stdout + result.stderr
        assert result.returncode == expected, (label, result)
        assert "Traceback" not in output, (label, result)
        if expected == 0:
            assert result.stdout.splitlines()[-1] == "R17 author-line PASS", (label, result)
        else:
            assert "::error::R17 author-line" in output, (label, result)
    print(f"ok   {len(CASES)} controls through run_rules.sh")

workflow = script.parents[2] / ".github/workflows/checks.yml"
text = workflow.read_text(encoding="utf-8")
trigger = re.search(r"(?ms)^  pull_request:\n((?:    .*\n)+)", text)
assert trigger and re.search(r"(?m)^    types: \[[^]]*\bedited\b", trigger.group(1)), "edited trigger missing"
print("ok   pull_request edited trigger is present")
print("PASS author-line controls")
