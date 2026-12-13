# SCRIPT: test_tracked_bytecode.py
"""Check R7 against already-tracked paths by comparing HEAD with itself."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

script = Path(__file__).resolve().with_name("check_branch_layout.py")
with TemporaryDirectory() as d:
    def git(*args):
        subprocess.run(["git", *args], cwd=d, check=True, capture_output=True)
    git("init", "-q")
    for name in ("café.pyc", "line\nbreak.pyc", "__pycache__/tracked.txt", "clean.txt"):
        p = Path(d) / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("fixture")
    git("add", ".")
    git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-qm", "fixture")
    def check():
        return subprocess.run([sys.executable, str(script), "HEAD", "HEAD"], cwd=d,
                              capture_output=True, text=True)
    result = check()
    assert result.returncode == 1, result
    for name in ("café.pyc", "line\nbreak.pyc", "__pycache__/tracked.txt"):
        assert f"tracked bytecode {name}" in result.stdout, result
        git("rm", "--", name)
    git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-qm", "clean")
    assert check().returncode == 0
print("PASS tracked bytecode controls")
