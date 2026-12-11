# SCRIPT: test_check_pr_body.py
"""Run from the repository root with Python 3."""
import os
from pathlib import Path
import subprocess
import sys

script = Path(__file__).with_name("check_pr_body.py")
for body, expected in (("Author: Open Math", 1), ("Author: Open Math   ", 1),
                       ("Author: Open Math DeepSeek", 0), ("Author: Dot", 0)):
    result = subprocess.run([sys.executable, str(script)],
                            env={**os.environ, "PR_BODY": body}, capture_output=True)
    assert result.returncode == expected, result
print("PASS author-line controls")
