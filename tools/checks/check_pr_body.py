# SCRIPT: check_pr_body.py
"""R17 author-line (REVIEW.md W36): the first line of the pull request body is `Author: <name>` (CONTRIBUTING.md).
Usage: PR_BODY="$body" python3 check_pr_body.py  (the workflow passes the body through the environment, never
interpolated into the shell). Exit 1 names the fix."""
import os, re, sys
body = os.environ.get("PR_BODY", "")
first = body.lstrip("\ufeff").splitlines()[0] if body.strip() else ""
if re.fullmatch(r"Author: (Jeromie|Dot|Claude|Samwise|Open Math\s+\S.*)", first.strip(), re.I):
    print("R17 author-line PASS"); sys.exit(0)
print(f"FAIL R17 author-line: first line is {first[:60]!r}. Fix: make the first line of the pull request body "
      "`Author: <Jeromie | Dot | Claude | Samwise | Open Math <lane>>` (whoever wrote it, whatever account opened it).")
sys.exit(1)
