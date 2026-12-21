# SCRIPT: test_rule_control_section.py
"""Regression cases for R16 (REVIEW.md W38, W60). No git required.

Usage: python3 test_rule_control_section.py [--repo <git-repo>] [--ref <ref>]
  --repo/--ref: also run stated() against every submissions/*/README.md at that ref
               (default: origin/main in the current repo, if git is available).
Exit 0 only if every case and every README on the ref passes as expected."""
import os, subprocess, sys
from rule_control_section import stated

# #20 README phrasing (submissions/dot-half-a-dot-roof/README.md on main): a real
# "## Error arithmetic and controls" section plus "**Negative controls:** ...".
PR20 = """# Can't Be Half a Dot

**Grade: proved** for the named empty window.

On the entire 515 wheel at degree 466, exactly the 37 starts 261247 through 261283 pass; there are 416 exact empty starts in total.

## Error arithmetic and controls

No floating-point trigonometry is used. Fixed-point intervals hold integer endpoints in units of 10⁻²⁴.

A separate complex-rotation evaluation checks all 416 exactly empty starts; the direct and rotation enclosures agree at the target. The other 379 empty starts have lower endpoint greater than one. Nonempty starts cannot have a valid upper bound below one.

**Negative controls:** Degree 465 fails even on the known empty target. The occupied matched window gives a roof above its raw count of 13, not a false certificate. A boundary start that narrowly fails the Fourier cutoff still has raw count zero.

## Replay

node replay.js
"""

# W60: a proper control section that uses 'none' in an innocent sense.
W60_INNOCENT = """# A result

**Grade:** proved.

## Negative control

We planted a wrong cap; none of the 37 starts passes it.
The replay prints the failing bound next to each start.

## Not checked

Nothing else.
"""

# W62: 'controls' then ';' then 'none of ...' in one sentence is not a denial.
W62_INNOCENT = """# A result

**Grade:** proved.

## Negative control

Both controls refused; none of the 37 starts passes them.
The replay prints each failing start.

## Not checked

Nothing else.
"""

# Denial forms that sit after the word and must still fail.
W62_DENIED = ["Negative control: none.", "The negative controls were not run.", "Negative control, none included.",
              "The failing control is not included in this folder."]

# Synthetic fails: denied control, and a heading that is not a control.
S1_DENIED = """# A result

**Grade:** proved.

## Replay

No negative control was run.

The command is `python3 replay.py`.

## Not checked

Nothing else.
"""

S2_VERSION = """# A result

**Grade:** proved.

## Version control

The receipt is pinned in SHA256SUMS.
Hashes are sha256.

## Not checked

Nothing else.
"""

# Extra denial forms that must still fail.
S_NONE_LINE = """# A result

**Grade:** proved.

## Negative control

We considered a planted bound.
None.

## Not checked

Nothing else.
"""

CASES = [
    (f"W62 denial still fails: {d!r}",
     "# A result\n\n## Negative control\n\n" + d + "\nThe replay was not otherwise described here at length.\n\n## Not checked\n\nNothing.\n", False)
    for d in W62_DENIED
] + [
    ("PR20 README phrasing", PR20, True),
    ("W60: 'none of the 37 starts passes it' in a real section", W60_INNOCENT, True),
    ("W62: 'Both controls refused; none of the 37 starts passes them.'", W62_INNOCENT, True),
    ("S1: 'No negative control was run.'", S1_DENIED, False),
    ("S2: '## Version control' heading only", S2_VERSION, False),
    ("generic denial below heading", "## Negative control\nNo fixture was run.\nThere is currently no test.", False),
    ("generic test prose lacks a specific case", "## Negative control\nThe test ran.\nThe program finally printed FAIL.", False),
    ("planted case and expected rejection", "## Negative control\nChange the cutoff from 42 to 43.\nThe checker must reject the witness.", True),
    ("section body is the whole line 'None.'", S_NONE_LINE, False),
]


def git_readmes(repo, ref):
    out = subprocess.run(
        ["git", "-C", repo, "ls-tree", "-r", "--name-only", ref, "--", "submissions"],
        capture_output=True, text=True, check=True).stdout.splitlines()
    for p in out:
        if p.endswith("/README.md") and p.count("/") == 2:
            text = subprocess.run(
                ["git", "-C", repo, "show", f"{ref}:{p}"],
                capture_output=True, text=True, check=True).stdout
            yield p, text


def main():
    fails = 0
    for name, text, want in CASES:
        got = stated(text.splitlines())
        if got != want:
            print(f"FAIL {name}: stated={got}, want {want}")
            fails += 1
        else:
            print(f"ok   {name}: stated={got}")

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
        # tools/checks/rules -> repo root, or a worktree of this PR
        guess = os.path.abspath(os.path.join(here, "..", "..", ".."))
        if os.path.isdir(os.path.join(guess, ".git")) or os.path.isfile(os.path.join(guess, ".git")):
            repo = guess
    if repo:
        n = 0
        for p, text in git_readmes(repo, ref):
            n += 1
            if not stated(text.splitlines()):
                print(f"FAIL {ref}:{p} (must pass on main)")
                fails += 1
            else:
                print(f"ok   {ref}:{p}")
        if n == 0:
            print(f"FAIL no submissions/*/README.md at {ref} in {repo}")
            fails += 1
        else:
            print(f"checked {n} README(s) at {ref}")
    else:
        print("skip tree check (no --repo and no .git above this file)")

    print("PASS" if not fails else f"{fails} failure(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
