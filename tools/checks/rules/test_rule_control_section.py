# SCRIPT: test_rule_control_section.py
"""Regression cases for R16 (REVIEW.md W38, W52, W60, W62).

Usage: python3 test_rule_control_section.py [--repo <git-repo>] [--ref <ref>]
  Every case runs directly through stated() and through the actual run_rules.sh.
  --repo/--ref: also run stated() against every submissions/*/README.md at that ref
               (default: origin/main in the current repo, if git is available).
Exit 0 only if every direct/runner case and every README on the ref passes as expected."""
import os, shutil, subprocess, sys
from pathlib import Path
from tempfile import TemporaryDirectory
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
    ("positive 'rejects it' outcome", "## Negative control\nWe planted a wrong cap. The checker rejects it.", True),
    ("negated 'did not reject it' outcome", "## Negative control\nWe planted a wrong cap. The checker did not reject it.", False),
    ("negated contraction outcome", "## Negative control\nWe planted a wrong cap. The checker doesn't reject it.", False),
    ("failed detection is not an outcome", "## Negative control\nWe planted a wrong cap. The checker failed to detect it.", False),
    ("absent rejection is not an outcome", "## Negative control\nWe planted a wrong cap. No rejection was recorded.", False),
    ("repaired outcome after historical failure", "## Negative control\nWe planted a wrong cap. The old checker did not reject it; the repaired checker rejects it.", True),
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


def fixture_git(repo, *args):
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)


def runner_cases(cases):
    """Run every documentation fixture through main's actual trusted-base runner."""
    here = Path(__file__).resolve().parent
    rule = here / "rule_control_section.py"
    lib = here / "_lib.py"
    runner = here.parent / "run_rules.sh"
    bad = 0
    for name, text, want in cases:
        with TemporaryDirectory() as tmp:
            repo = Path(tmp)
            rules = repo / "tools/checks/rules"
            rules.mkdir(parents=True)
            shutil.copyfile(rule, rules / rule.name)
            shutil.copyfile(lib, rules / lib.name)
            fixture_git(repo, "init", "-q")
            fixture_git(repo, "config", "user.name", "Fixture")
            fixture_git(repo, "config", "user.email", "fixture@example.invalid")
            fixture_git(repo, "add", ".")
            fixture_git(repo, "commit", "-qm", "trusted base")
            fixture_git(repo, "branch", "-M", "main")
            fixture_git(repo, "checkout", "-qb", "candidate")
            readme = repo / "submissions/sample/README.md"
            readme.parent.mkdir(parents=True)
            readme.write_text(text, encoding="utf-8")
            fixture_git(repo, "add", ".")
            fixture_git(repo, "commit", "-qm", "candidate README")
            (repo / "rt").mkdir()
            env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "RUNNER_TEMP": str(repo / "rt")}
            result = subprocess.run(
                ["bash", str(runner), "main", "HEAD"], cwd=repo, env=env,
                capture_output=True, text=True, encoding="utf-8")
            if want:
                ok = result.returncode == 0 and "R16 control-is-stated PASS" in result.stdout
            else:
                ok = result.returncode != 0 and "FAIL R16 control-is-stated:" in result.stdout
            ok = ok and "Traceback" not in result.stdout + result.stderr
            if ok:
                print(f"ok   runner {name}: exit {result.returncode}")
            else:
                print(f"FAIL runner {name}: exit {result.returncode}, want stated={want}")
                print(result.stdout, end="")
                print(result.stderr, end="")
                bad += 1
    return bad


def main():
    fails = 0
    for name, text, want in CASES:
        got = stated(text.splitlines())
        if got != want:
            print(f"FAIL {name}: stated={got}, want {want}")
            fails += 1
        else:
            print(f"ok   {name}: stated={got}")

    fails += runner_cases(CASES)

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
