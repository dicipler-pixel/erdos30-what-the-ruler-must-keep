# SCRIPT: MSTAR_REPAIR_CONTROL_02
#
# Corrected repair control. It is a new file: the original repair_control.py
# is left byte-identical to main.
#
# v1 treats any nonzero exit after the "defects confirmed present" count
# line as a caught repair. Replacing the checker's "RESULT: FAIL" print
# with a late exception still yields a PASS receipt. This version requires
# exit 1, an explicit RESULT: FAIL line, and DEFECT PRESENT: False in the
# intended section. A crash or any other nonzero exit is a FAILED control,
# not a catch. A committed crash-rejection case checks that this gate holds.
#
# It also runs the in-place C1 qualification that v1's checker missed, and
# it drives check_defects_v2.py rather than check_defects.py.
#
# Run:  python3 repair_control_v2.py
# Output committed beside this file as repair_control_v2.out.

import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
SOURCES = ("openmath-order-invariant", "openmath-split-class-span")
CHECKER_NAME = "check_defects_v2.py"

RESULT_PRINT = '    print("RESULT: PASS" if ok else "RESULT: FAIL")'
LATE_CRASH = (
    "    if ok:\n"
    '        print("RESULT: PASS")\n'
    "    else:\n"
    '        raise RuntimeError("late crash after the count line")'
)


def build(root):
    # A minimal tree that check_defects_v2.py can run against.
    subs = os.path.join(root, "submissions")
    os.makedirs(subs, exist_ok=True)
    for name in SOURCES:
        shutil.copytree(os.path.join(REPO, "submissions", name),
                        os.path.join(subs, name))
    mine = os.path.join(subs, "openmath-mstar-corrections")
    os.makedirs(mine, exist_ok=True)
    shutil.copy(os.path.join(HERE, CHECKER_NAME), mine)
    return os.path.join(mine, CHECKER_NAME)


def edit(root, relative, old, new):
    path = os.path.join(root, "submissions", relative)
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    if old not in text:
        raise SystemExit(f"repair target not found in {relative}: {old[:60]!r}")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text.replace(old, new, 1))


def inject_late_crash(script):
    with open(script, encoding="utf-8") as handle:
        text = handle.read()
    if LATE_CRASH in text:
        return
    if RESULT_PRINT not in text:
        raise SystemExit("RESULT print not found in checker; crash injection failed")
    with open(script, "w", encoding="utf-8") as handle:
        handle.write(text.replace(RESULT_PRINT, LATE_CRASH, 1))


# Each entry: defect id, a short name, and the edits that repair it.
REPAIRS = [
    ("C1-code", "give m_star_maximum an empty-pool return",
     [("openmath-order-invariant/order_invariant.py",
       "    return max(levels)",
       "    return 1 if not levels else max(levels)")]),
    ("C1-readme", "qualify the identity sentence",
     [("openmath-order-invariant/README.md",
       "The identity is proved in general;",
       "The identity is proved for a nonempty ruler pool;")]),
    ("C1-qualify", "qualify the identity sentence in place",
     [("openmath-order-invariant/README.md",
       "The identity is proved in general;",
       "The identity is proved in general when the ruler pool is nonempty;")]),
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
    ("C9", "remove the hypergraph claim from the general list",
     [("openmath-order-invariant/README.md",
       "and it is *not* a function of the fixed-`N` hypergraph",
       "and it is not a function of the size of the set alone")]),
]


def run(script):
    result = subprocess.run([sys.executable, script], capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr


def section_block(out, defect_id):
    key = defect_id.split("-")[0]
    lines = out.splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.match(rf"^{re.escape(key)}\s", line):
            start = i
            break
    if start is None:
        return ""
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if re.match(r"^C\d+\s", lines[j]) or lines[j].startswith("="):
            end = j
            break
    return "\n".join(lines[start:end])


def classify(code, out, defect_id=None):
    # A proper catch is exit 1, RESULT: FAIL, and DEFECT PRESENT: False
    # in the intended section. Any crash or other nonzero exit is a failed
    # control, not a catch.
    count = ""
    for line in out.splitlines():
        if "defects confirmed present" in line:
            count = line.split(":")[-1].strip()
    if code == 0:
        return False, "MISSED", count
    if code != 1 or "RESULT: FAIL" not in out:
        return False, "CRASH", count
    if defect_id is not None:
        block = section_block(out, defect_id)
        if "DEFECT PRESENT: False" not in block:
            return False, "WRONG-SECTION", count
    return True, "caught", count


def main():
    print("MSTAR_REPAIR_CONTROL_02")
    print("=" * 78)
    print("Each repair must make check_defects_v2.py fail cleanly:")
    print("exit 1, an explicit FAIL verdict, and DEFECT PRESENT: False")
    print("in the repaired section. A crash is a failed control, not a catch.")

    failures = 0

    # ------------------------------------------------------------------ baseline
    with tempfile.TemporaryDirectory() as root:
        script = build(root)
        code, out, _err = run(script)
        baseline_ok = code == 0 and "RESULT: PASS" in out and "9 of 9" in out
        print(f"\nbaseline, no repair: exit {code}, "
              f"{'9 of 9 confirmed' if baseline_ok else 'NOT 9 of 9 PASS'}")
        if not baseline_ok:
            failures += 1
            print("    the unmodified tree must pass; control is invalid")

    # ------------------------------------------------------------------ repairs
    print("\nrepairs, each must be detected as a clean fail:")
    for name, description, edits in REPAIRS:
        with tempfile.TemporaryDirectory() as root:
            script = build(root)
            for relative, old, new in edits:
                edit(root, relative, old, new)
            code, out, _err = run(script)
            caught, status, count = classify(code, out, name)
            print(f"  {name:<12} {description:<46} {status:<13} ({count})")
            if not caught:
                failures += 1

    # ------------------------------------------------------------------ crash rejection
    print("\ncrash rejection, a late exception must not count as a catch:")
    with tempfile.TemporaryDirectory() as root:
        script = build(root)
        # Apply a real repair so the checker would have failed cleanly.
        for relative, old, new in REPAIRS[2][2]:  # C1-qualify
            edit(root, relative, old, new)
        inject_late_crash(script)
        code, out, _err = run(script)
        caught, status, count = classify(code, out, "C1-qualify")
        if caught:
            failures += 1
            print(f"  late crash after C1-qualify                 MISCOUNTED as caught ({count})")
        else:
            print(f"  late crash after C1-qualify                 rejected     ({status}, exit {code})")

    # ------------------------------------------------------------------ verdict
    print("\n" + "=" * 78)
    print(f"repairs tested: {len(REPAIRS)}, failures: {failures}")
    ok = failures == 0
    print("RESULT: PASS" if ok else "RESULT: FAIL")
    print("PASS means every minimal repair makes the v2 defect check fail cleanly,")
    print("and a late crash is rejected as a failed control rather than a catch.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
