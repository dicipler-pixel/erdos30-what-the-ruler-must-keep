# SCRIPT: test_folder_manifest_unicode.py
"""Run this rule control from the repository root with #21's _lib.py available."""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

rule = Path(__file__).with_name("rule_folder_manifest.py")
with TemporaryDirectory() as d:
    def git(*args):
        subprocess.run(["git", *args], cwd=d, check=True, capture_output=True)
    git("init", "-q")
    git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "--allow-empty", "-qm", "base")
    git("tag", "base-fixture")
    path = Path(d) / 'submissions/café/README.md'
    path.parent.mkdir(parents=True)
    path.write_text('A result.\n', encoding="utf-8")
    def test(code, marker):
        git("add", ".")
        git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "-qm", "test")
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        result = subprocess.run([sys.executable, str(rule), "base-fixture", "HEAD"], cwd=d,
                                env=env, capture_output=True, text=True)
        assert result.returncode == code and marker in result.stdout, result
        assert "Traceback" not in result.stderr, result
    test(1, 'café/')
    (path.parent / 'SHA256SUMS').write_text('0' * 64 + '  README.md\n')
    test(0, "PASS")
print("PASS test_folder_manifest_unicode.py")
