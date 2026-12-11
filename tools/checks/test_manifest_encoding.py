# SCRIPT: test_manifest_encoding.py
"""Test both entry points from the repository root."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

checks = Path(__file__).resolve().parent
with TemporaryDirectory() as d:
    def git(*args):
        subprocess.run(["git", *args], cwd=d, check=True, capture_output=True)
    git("init", "-q")
    git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
        "commit", "--allow-empty", "-qm", "base")
    folder = Path(d) / "submissions" / "sample"
    folder.mkdir(parents=True)
    (folder / "README.md").write_text("Proved.\n## Not checked\nNegative control.\n")
    (folder / "receipt.out").write_text("PASS\n")
    (folder / "SHA256SUMS").write_bytes(b"\xff\n")
    git("add", ".")
    git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-qm", "bad")
    for name, refs in (("check_branch_layout.py", ["HEAD^", "HEAD"]),
                       ("check_manifests.py", ["HEAD"])):
        p = subprocess.run([sys.executable, str(checks / name), *refs], cwd=d,
                           capture_output=True, text=True)
        assert p.returncode == 1 and "submissions/sample/SHA256SUMS" in p.stdout, p
        assert "invalid UTF-8 at byte 0" in p.stdout and "Traceback" not in p.stderr, p
print("PASS malformed manifest tests")
