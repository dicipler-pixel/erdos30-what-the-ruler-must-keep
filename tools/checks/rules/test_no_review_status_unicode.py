# SCRIPT: test_no_review_status_unicode.py
"""Run R11 through the merged trusted-base runner on real Git fixtures."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

here = Path(__file__).resolve()
runner = here.parents[1] / "run_rules.sh"
with TemporaryDirectory() as d:
    root = Path(d)
    def git(*args):
        return subprocess.run(["git", *args], cwd=d, check=True, capture_output=True, text=True)
    git("init", "-q")
    rules = root / "tools/checks/rules"
    rules.mkdir(parents=True)
    shutil.copy2(here.with_name("rule_no_review_status.py"), rules)
    shutil.copy2(here.with_name("_lib.py"), rules)
    git("add", ".")
    git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "-qm", "trusted base")
    base = git("rev-parse", "HEAD").stdout.strip()
    path = root / "submissions/sample/café.md"
    path.parent.mkdir(parents=True)
    (root / "rt").mkdir()

    def test(label, text, code, marker):
        path.write_text(text, encoding="utf-8")
        git("add", ".")
        git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "--allow-empty", "-qm", label)
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PR_BODY": "Author: samwise",
               "RUNNER_TEMP": str(root / "rt")}
        result = subprocess.run(["bash", str(runner), base, "HEAD"], cwd=d, env=env,
                                capture_output=True, text=True)
        output = result.stdout + result.stderr
        assert result.returncode == code and marker in output, (label, result)
        assert "Traceback" not in output, (label, result)
        print(f"ok   {label} (exit {result.returncode})")

    for label, text in [
        ("Unicode pending review", "The review is pending.\n"),
        ("Markdown label", "Review: pending.\n"),
        ("emphasized Markdown label", "**Review:** *pending*.\n"),
        ("emphasized status", "The review is *pending*.\n"),
        ("soft-wrapped status", "The review is\npending.\n"),
        ("review until-someone context", "Open until someone else has replayed it.\n"),
    ]:
        test(label, text, 1, "café.md")
    for label, text in [
        ("Unicode valid text", "Reviewed results are recorded.\n"),
        ("innocent until-someone sentence", "This lemma will hold until someone else improves the bound.\n"),
        ("dated historical status", "At the time the review was\npending.\n"),
        ("blank lines are not soft wraps", "The review is\n\npending.\n"),
    ]:
        test(label, text, 0, "R11 no-review-status PASS")
print("PASS test_no_review_status_unicode.py")
