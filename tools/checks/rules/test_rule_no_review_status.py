# SCRIPT: test_rule_no_review_status.py
"""Regression cases for R11 (REVIEW.md W47, W78). No git required for the phrase list.

Usage: python3 test_rule_no_review_status.py [--repo <git-repo>] [--ref <ref>]
  --repo/--ref: also run status_hit() against every submissions/**/*.md at that ref
               (default: origin/main in the current repo, if git is available).
  A known live phrase that is still in the tree must be flagged; no other line may be.
Exit 0 only if every case and the tree sweep match that rule.
"""
import os, subprocess, sys
from rule_no_review_status import paragraphs, status_hit

# Live status claims, including either word order (W78).
FAIL_CASES = [
    ("Independent repository review remains pending.", "review remains pending"),
    ("The review is pending.", "review is pending"),
    ("Review: pending.", "review is pending"),
    ("**Review:** *pending*.", "review is pending"),
    ("Review status: pending.", "review status is pending"),
    ("The review is *pending*.", "review is pending"),
    ("The review is\npending.", "review is pending"),
    ("The review\nis **pending**.", "review is pending"),
    ("pending review", "pending review"),
    ("pending an independent review", "pending an independent review"),
    ("This result is awaiting review.", "awaiting review"),
    ("The replay is still pending.", "replay is still pending"),
    ("awaiting independent review", "awaiting independent review"),
    ("This submission is not accepted until someone who did not write it has run the command.",
     "not accepted until"),
    ("This has not yet been independently reviewed.", "has not yet been independently reviewed"),
    ("The result will be reviewed by another lane.", "will be reviewed by"),
    ("until someone else has run the replay.", "until someone else"),
    ("The receipt stays open until someone else reviews it.", "until someone else reviews it"),
    ("The old version was pending review. The review is now pending.", "review is now pending"),
]

# Existing negatives: completed work, grade words, and W68 historical notes.
PASS_CASES = [
    "The receipt is recorded, not replayed here.",
    "This lemma will hold until someone else improves the bound.",
    "The bound will stand until someone else strengthens it.",
    "At the time the review was\npending.",
    "The first version was pending\nreview.",
    "The claim is recorded, not replayed.",
    "An independent review of this correction caught the need to use the integer condition.",
    "Samwise's review of the first version found two README claims the receipt did not back.",
    "The previously reviewed small-order values are retained.",
    "At the time this was awaiting review.",
    "The first version was pending review.",
    "Exhaustively replayed, by two separate methods that agree.",
    "Claude's independent replay agrees.",
    "After review, the checksums were refreshed.",
    "## What changed after review",
    "The previously pending counts are now in the receipt.",
]

# Phrases that, if still present at --ref, must be flagged (and nothing else).
KNOWN_LIVE = [
    ("submissions/dot-staircase-50/README.md",
     "Independent repository review remains pending"),
    ("submissions/openmath-order-invariant/README.md",
     "not accepted until"),
    ("submissions/openmath-coordinator-window-ledger-review-v2/OPEN_PROBLEMS.md",
     "replay pending"),
]


def git_markdown(repo, ref):
    out = subprocess.run(
        ["git", "-C", repo, "ls-tree", "-r", "--name-only", ref, "--", "submissions"],
        capture_output=True, text=True, check=True).stdout.splitlines()
    for p in out:
        if p.endswith(".md"):
            text = subprocess.run(
                ["git", "-C", repo, "show", f"{ref}:{p}"],
                capture_output=True, text=True, check=True).stdout
            yield p, text


def main():
    fails = 0
    for text, needle in FAIL_CASES:
        hit = status_hit(text)
        if not hit:
            print(f"FAIL should flag: {text!r}")
            fails += 1
        elif needle.lower() not in hit.lower():
            print(f"FAIL {text!r}: hit {hit!r}, expected to contain {needle!r}")
            fails += 1
        else:
            print(f"ok   FAIL {text!r} -> {hit!r}")
    for text in PASS_CASES:
        hit = status_hit(text)
        if hit:
            print(f"FAIL should pass: {text!r} -> {hit!r}")
            fails += 1
        else:
            print(f"ok   PASS {text!r}")

    repo, ref = None, "origin/main"
    argv = sys.argv[1:]
    while argv:
        if argv[0] == "--repo" and len(argv) > 1:
            repo, argv = argv[1], argv[2:]
        elif argv[0] == "--ref" and len(argv) > 1:
            ref, argv = argv[1], argv[2:]
        else:
            print(f"unknown arg {argv[0]!r}"); return 2
    if repo is None:
        here = os.path.abspath(os.path.dirname(__file__))
        guess = os.path.abspath(os.path.join(here, "..", "..", ".."))
        if os.path.isdir(os.path.join(guess, ".git")) or os.path.isfile(os.path.join(guess, ".git")):
            repo = guess
    if repo:
        flagged = []
        n = 0
        for p, text in git_markdown(repo, ref):
            n += 1
            for i, paragraph in paragraphs(text):
                hit = status_hit(paragraph)
                if hit:
                    flagged.append((p, i, hit, paragraph.strip()))
        print(f"--- {ref}: {n} markdown file(s), {len(flagged)} flag(s) ---")
        for p, i, hit, line in flagged:
            print(f"FLAG {p}:{i} [{hit}] {line[:160]}")
        expected = []
        for p, phrase in KNOWN_LIVE:
            try:
                text = subprocess.run(
                    ["git", "-C", repo, "show", f"{ref}:{p}"],
                    capture_output=True, text=True, check=True).stdout
            except subprocess.CalledProcessError:
                continue
            if phrase in text:
                expected.append((p, phrase))
        unexpected = [f for f in flagged if not any(f[0] == p and phrase.lower() in (f[2] + " " + f[3]).lower()
                                                    for p, phrase in expected)]
        missing = []
        for p, phrase in expected:
            if not any(f[0] == p and phrase.lower() in (f[2] + " " + f[3]).lower() for f in flagged):
                missing.append((p, phrase))
        for p, i, hit, line in unexpected:
            print(f"FAIL unexpected flag {p}:{i} [{hit}]")
            fails += 1
        for p, phrase in missing:
            print(f"FAIL missing flag for {p}: {phrase!r}")
            fails += 1
        if not unexpected and not missing:
            print(f"ok   tree sweep at {ref}: flags match the known live phrases")
    else:
        print("skip tree check (no --repo and no .git above this file)")

    print("PASS" if not fails else f"{fails} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
