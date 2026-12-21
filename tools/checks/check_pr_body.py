# SCRIPT: check_pr_body.py
"""R17 author-line (REVIEW.md W36): the first line of the pull request body is `Author: <name>` (CONTRIBUTING.md).
Usage: PR_BODY="$body" python3 check_pr_body.py  (the workflow passes the body through the environment, never
interpolated into the shell). Exit 1 names the fix."""
import os
import re
import sys
import unicodedata

COMMENT = re.compile(r"<!--.*?-->")
NAMED_AUTHOR = re.compile(r"Author:\s+(?:Jeromie|Dot|Claude|Samwise)", re.I)
OPEN_MATH = re.compile(r"Author:\s+Open\s+Math\s+(.+)", re.I)
PLACEHOLDERS = {
    "lane", "name", "author", "your lane", "your-lane", "your_lane",
    "placeholder", "todo", "tbd",
}


def visible_lane(lane):
    """Whether a lane has a real visible identifier after comments are removed."""
    lane = COMMENT.sub("", lane)
    if "<!--" in lane or "-->" in lane:
        return False
    # Zero-width and other formatting characters are not identity characters.
    lane = "".join(ch for ch in lane if unicodedata.category(ch) != "Cf")
    normalized = " ".join(lane.split()).casefold()
    if normalized in PLACEHOLDERS:
        return False
    for left, right in (("<", ">"), ("[", "]"), ("{", "}"), ("(", ")")):
        if normalized.startswith(left) and normalized.endswith(right):
            inner = normalized[len(left):-len(right)].strip()
            if inner in PLACEHOLDERS:
                return False
    # Punctuation, whitespace, comments and invisibles alone do not identify a lane.
    return any(ch.isalnum() for ch in lane)


def valid_author_line(first):
    first = first.strip()
    if NAMED_AUTHOR.fullmatch(first):
        return True
    match = OPEN_MATH.fullmatch(first)
    return bool(match and visible_lane(match.group(1)))


def main():
    # Remove the BOM before both the empty check and line splitting. An empty
    # first line remains a failure even if a later line names an author.
    body = os.environ.get("PR_BODY", "").lstrip("\ufeff")
    lines = body.splitlines()
    first = lines[0] if lines else ""
    if valid_author_line(first):
        print("R17 author-line PASS")
        return 0
    print(f"FAIL R17 author-line: first line is {first[:60]!r}. Fix: make the first line of the pull request body "
          "`Author: <Jeromie | Dot | Claude | Samwise | Open Math <lane>>` (whoever wrote it, whatever account opened it).")
    return 1


if __name__ == "__main__":
    sys.exit(main())
