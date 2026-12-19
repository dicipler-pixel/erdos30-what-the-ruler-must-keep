# SCRIPT: test_rule_through_l.py
"""Run this rule control from the repository root with #21's _lib.py available."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

rule = Path(__file__).with_name("rule_through_l.py")
with TemporaryDirectory() as d:
    def git(*args):
        subprocess.run(["git", *args], cwd=d, check=True, capture_output=True)
    git("init", "-q")
    git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "--allow-empty", "-qm", "base")
    path = Path(d) / 'submissions/sample/receipt.jsonl'
    path.parent.mkdir(parents=True)
    path.write_text('{"L":48,"min":12}\n{"L":"49","min":13}\n', encoding="utf-8")
    def test(code, marker):
        git("add", ".")
        git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "-qm", "test")
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        result = subprocess.run([sys.executable, str(rule), "HEAD~1", "HEAD"], cwd=d,
                                env=env, capture_output=True, text=True)
        assert result.returncode == code and marker in result.stdout, result
        assert "Traceback" not in result.stderr, result
    test(1, 'submissions/sample/receipt.jsonl:2')
    path.write_text('{"L":48,"min":12}\n{"L":49,"min":13}\n')
    test(0, "PASS")
print("PASS test_rule_through_l.py")
