# SCRIPT: MSTAR_REPAIR_CONTROL_01
#
# The claim this folder makes is that check_defects.py FAILS when a defect is
# repaired. This script tests that claim instead of asserting it.
#
# For each of the nine defects it builds a fresh copy of the two source folders,
# applies one minimal repair to the copy, runs check_defects.py against it, and
# requires a nonzero exit. It then runs the unmodified copy and requires the
# opposite, so a control that fails for the wrong reason cannot pass.
#
# Nothing in the repository is modified: every copy lives under a temporary
# directory that is removed at the end.
#
# Run:  python3 repair_control.py
# Output committed beside this file as repair_control.out.

import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
SOURCES = ("openmath-order-invariant", "openmath-split-class-span",
           "openmath-homometry-small-k")


def build(root):
    """A minimal tree that check_defects.py can run against."""
    subs = os.path.join(root, "submissions")
    os.makedirs(subs, exist_ok=True)
    for name in SOURCES:
        shutil.copytree(os.path.join(REPO, "submissions", name),
                        os.path.join(subs, name))
    mine = os.path.join(subs, "openmath-mstar-corrections")
    os.makedirs(mine, exist_ok=True)
    shutil.copy(os.path.join(HERE, "check_defects_fixed.py"), os.path.join(mine, "check_defects.py"))
    return os.path.join(mine, "check_defects.py")


def edit(root, relative, old, new):
    path = os.path.join(root, "submissions", relative)
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    if old not in text:
        raise SystemExit(f"repair target not found in {relative}: {old[:60]!r}")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text.replace(old, new, 1))


# Each entry: defect id, a short name, and the edits that repair it.
REPAIRS = [
    ("C1-code", "give m_star_maximum an empty-pool return",
     [("openmath-order-invariant/order_invariant.py",
       "    return max(levels)",
       "    return 1 if not levels else max(levels)")]),
    # The variant that defeated the previous version: an in-place qualification
    # that leaves the earlier prefix intact. It must now be caught.
    ("C1-qualif", "qualify the sentence in place, prefix intact",
     [("openmath-order-invariant/README.md",
       "The identity is proved in general; the counts are these two orders only.",
       "The identity is proved in general when the ruler pool is nonempty; the counts are these two orders only.")]),
    ("C1-readme", "qualify the identity sentence",
     [("openmath-order-invariant/README.md",
       "The identity is proved in general;",
       "The identity is proved for a nonempty ruler pool;")]),
    # C2 lives in two places: the script that prints it and the committed receipt
    # that contains it. Repairing only the script leaves the receipt false, so the
    # detector is right to keep firing. A real repair touches both.
    ("C2", "drop the bound from the verdict, script and receipt",
     [("openmath-order-invariant/order_invariant.py",
       '    print("ruler; among non-rulers it is bounded by the ruler-to-ruler levels, here 3")',
       '    print("ruler; non-rulers at this order reach 5")'),
      ("openmath-order-invariant/receipt.out",
       "ruler; among non-rulers it is bounded by the ruler-to-ruler levels, here 3",
       "ruler; non-rulers at this order reach 5")]),
    ("C3", "withdraw the erratum's assurance",
     [("openmath-order-invariant/ERRATUM.md",
       "the receipt and the verdict were right",
       "the receipt was right but the verdict was not")]),
    ("C4", "retitle to the span claim",
     [("openmath-split-class-span/README.md",
       "# No split class below seven marks, and span 25 is the smallest span that carries one",
       "# No split at six or fewer marks through span 60, with the smallest split span at 25")]),
    ("C5", "name the true separation in the control",
     [("openmath-split-class-span/README.md",
       "they are not: one carries the difference 3 three times, the other does not",
       "they are not: one holds 8 and 12, the other 14 and 15")]),
    ("C6", "call the empty-pool value 1",
     [("openmath-split-class-span/split_classes.py",
       'print("    because below it there is no genuine ruler and m* is undefined.")',
       'print("    because below it there is no genuine ruler, and m* is 1 throughout.")')]),
    ("C7", "stop capturing stderr",
     [("openmath-split-class-span/README.md",
       "python3 split_classes.py > verify.out 2>&1",
       "python3 split_classes.py > verify.out 2>/dev/null")]),
    ("C8", "state that two counts changed",
     [("openmath-split-class-span/README.md",
       "No number in the sweep, no split class, and no part of the method changed.",
       "No split class and no part of the method changed; two sweep counts did.")]),
    # Adding a qualifier while keeping the claim is not a repair: the detector
    # matches the claim string, so the clause has to go. This is the same error a
    # first draft of the C9 detector made in the opposite direction.
    ("C10", "state the reconstruction's origin without naming an author",
     [("openmath-homometry-small-k/README.md",
       "The five-mark reconstruction is Claude's, given in review of `submissions/openmath-split-class-span/`;",
       "The five-mark reconstruction reached this lane during review of `submissions/openmath-split-class-span/`, and the repository records no author for it;")]),
    ("C9", "remove the hypergraph claim from the general list",
     [("openmath-order-invariant/README.md",
       "and it is *not* a function of the fixed-`N` hypergraph",
       "and it is not a function of the size of the set alone")]),
]


def run(script):
    result = subprocess.run([sys.executable, script], capture_output=True, text=True)
    return result.returncode, result.stdout


def verdict(code, out, total):
    """A repair counts as caught only if the checker actually decided.

    Exit 1 alone is not enough: a checker that crashes after printing its count
    also exits nonzero. This requires the explicit RESULT: FAIL line AND a drop
    in the number of sections reporting DEFECT PRESENT: True, so a crash cannot
    be mistaken for a detection.
    """
    still_true = out.count("DEFECT PRESENT: True")
    decided = "RESULT: FAIL" in out
    detected = (code == 1) and decided and still_true < total
    return detected, still_true, decided


def main():
    print("MSTAR_REPAIR_CONTROL_01")
    print("=" * 78)
    print("Each repair must make check_defects.py fail. The unmodified copy must pass.")

    failures = 0

    # ------------------------------------------------------------------ baseline
    with tempfile.TemporaryDirectory() as root:
        script = build(root)
        code, out = run(script)
        TOTAL_DEFECTS = out.count("DEFECT PRESENT: True")
        baseline_ok = code == 0 and "RESULT: PASS" in out and TOTAL_DEFECTS > 0
        print(f"\nbaseline, no repair: exit {code}, defects present "
              f"{TOTAL_DEFECTS}")
        if not baseline_ok:
            failures += 1
            print("    the unmodified tree must pass; control is invalid")

    # ------------------------------------------------------------------ repairs
    print("\nrepairs, each must be detected:")
    for name, description, edits in REPAIRS:
        with tempfile.TemporaryDirectory() as root:
            script = build(root)
            for relative, old, new in edits:
                edit(root, relative, old, new)
            code, out = run(script)
            caught, still_true, decided = verdict(code, out, TOTAL_DEFECTS)
            status = "caught" if caught else "MISSED"
            detail = f"exit {code}, still true {still_true}, FAIL line {decided}"
            print(f"  {name:<12} {description:<44} {status:<7} ({detail})")
            if not caught:
                failures += 1

    # ------------------------------------------------------------------ crash
    # A checker that crashes after printing its count exits nonzero while having
    # detected nothing. The control must refuse to count that as a catch.
    print("\ncrash control: a checker that dies after its count is not a catch")
    with tempfile.TemporaryDirectory() as root:
        script = build(root)
        with open(script, encoding="utf-8") as handle:
            text = handle.read()
        marker = '    print("RESULT: PASS" if ok else "RESULT: FAIL")'
        if marker not in text:
            raise SystemExit("crash control: marker not found in the checker")
        with open(script, "w", encoding="utf-8") as handle:
            handle.write(text.replace(marker,
                '    raise SystemExit(3)   # simulated crash before the verdict\n' + marker, 1))
        edit(root, "openmath-split-class-span/README.md",
             "# No split class below seven marks, and span 25 is the smallest span that carries one",
             "# No split at six or fewer marks through span 60")
        code, out = run(script)
        caught, still_true, decided = verdict(code, out, TOTAL_DEFECTS)
        print(f"  crashing checker, one repair applied: exit {code}, "
              f"still true {still_true}, FAIL line {decided}")
        print(f"    counted as caught: {caught}  "
              f"({'correct' if not caught else 'WRONG - a crash is not a detection'})")
        if caught:
            failures += 1

    # ------------------------------------------------------------------ verdict
    print("\n" + "=" * 78)
    print(f"repairs tested: {len(REPAIRS)}, failures: {failures}")
    ok = failures == 0
    print("RESULT: PASS" if ok else "RESULT: FAIL")
    print("PASS means every minimal repair makes the defect check fail, so the folder's")
    print("central claim -- that it fails if a defect is repaired -- is itself tested.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
