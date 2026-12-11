# SCRIPT: MSTAR_REPAIR_CONTROL_02
#
# Corrected repair control. It is a new file: the original repair_control.py
# is left byte-identical to main.
#
# v1 treats any nonzero exit after the "defects confirmed present" count
# line as a caught repair. A crash before or after the FAIL line still
# yields a PASS receipt, because both exit 1 and the control ignores the
# traceback. This version counts a repair as caught only on a clean
# failure: exit 1, an explicit RESULT: FAIL line, DEFECT PRESENT: False
# in the intended section, CHECK COMPLETE, an empty stderr, and a final
# stdout line "EXIT: 1" printed by check_defects_v2.py as its last act,
# which must equal the real exit code, with nothing after it. A crash
# anywhere is a failed control, not a catch: an exception, a SystemExit
# with a message on stderr, os._exit with another code, or a signal
# (SIGABRT, SIGKILL) after CHECK COMPLETE. Committed crash-before-FAIL,
# crash-after-FAIL and fatal-after-sentinel cases check that this gate
# holds.
#
# It also runs the in-place C1 qualification that v1's checker missed, and
# it drives check_defects_v2.py rather than check_defects.py. This is the
# recommended repair control. The original repair_control.py is historical
# evidence only and must not be run or copied as the checker.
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

SENTINEL = "CHECK COMPLETE"
EXIT_DECL = re.compile(r"^EXIT: (-?\d+)$")
RESULT_PRINT = '    print("RESULT: PASS" if ok else "RESULT: FAIL")'
SENTINEL_PRINT = '    print("CHECK COMPLETE")'
CRASH_BEFORE_FAIL = (
    "    if ok:\n"
    '        print("RESULT: PASS")\n'
    "    else:\n"
    '        raise RuntimeError("late crash before the FAIL line")'
)
CRASH_AFTER_FAIL = (
    '    print("CHECK COMPLETE")\n'
    "    if not ok:\n"
    '        raise RuntimeError("late crash after the FAIL line")'
)
EXIT_DECL_PRINT = '    print(f"EXIT: {exit_code}", flush=True)'
# Fatal exits after CHECK COMPLETE and before the exit declaration.
FATAL_AFTER_SENTINEL = {
    "SystemExit(msg), stderr text": (
        "    if not ok:\n"
        '        raise SystemExit("fatal checker abort after sentinel")\n'
    ),
    "os._exit(3), no stderr": (
        "    sys.stdout.flush()\n"
        "    if not ok:\n"
        "        os._exit(3)\n"
    ),
    "SIGABRT, no stderr": (
        "    sys.stdout.flush()\n"
        "    if not ok:\n"
        "        import signal\n"
        "        os.kill(os.getpid(), signal.SIGABRT)\n"
    ),
    "SIGKILL, no stderr": (
        "    sys.stdout.flush()\n"
        "    if not ok:\n"
        "        import signal\n"
        "        os.kill(os.getpid(), signal.SIGKILL)\n"
    ),
}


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


def _rewrite(script, old, new, already):
    with open(script, encoding="utf-8") as handle:
        text = handle.read()
    if already in text:
        return
    if old not in text:
        raise SystemExit(f"injection target not found in {script}")
    with open(script, "w", encoding="utf-8") as handle:
        handle.write(text.replace(old, new, 1))


def inject_crash_before_fail(script):
    _rewrite(script, RESULT_PRINT, CRASH_BEFORE_FAIL, CRASH_BEFORE_FAIL)


def inject_crash_after_fail(script):
    _rewrite(script, SENTINEL_PRINT, CRASH_AFTER_FAIL, CRASH_AFTER_FAIL)


def inject_fatal_after_sentinel(script, kind):
    fatal = FATAL_AFTER_SENTINEL[kind]
    _rewrite(script, EXIT_DECL_PRINT, fatal + EXIT_DECL_PRINT, fatal)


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


def last_stdout_line(out):
    lines = (out or "").splitlines()
    return lines[-1] if lines else ""


def has_crash_text(*chunks):
    text = "\n".join(chunk or "" for chunk in chunks)
    if "Traceback" in text:
        return True
    if re.search(r"^[A-Za-z_][A-Za-z0-9_]*(Error|Exception): ", text, re.M):
        return True
    return False


def has_result(out, expected):
    results = [line.strip() for line in out.splitlines()
               if line.strip().startswith("RESULT:")]
    return results == [f"RESULT: {expected}"]


def has_defect(out, defect_id, expected):
    markers = [line.strip() for line in section_block(out, defect_id).splitlines()
               if line.strip().startswith("DEFECT PRESENT:")]
    return markers == [f"DEFECT PRESENT: {expected}"]


def baseline_pass(code, out, err):
    lines = out.splitlines()
    return (code == 0 and err == "" and not has_crash_text(out, err)
            and lines[-2:] == [SENTINEL, "EXIT: 0"]
            and has_result(out, "PASS")
            and "defects confirmed present in the merged files: 9 of 9" in lines
            and all(has_defect(out, f"C{n}", True) for n in range(1, 10)))


def classify(code, out, err, defect_id=None):
    # A proper catch is a clean, deliberate failure only:
    #   - stderr is completely empty;
    #   - the last stdout line is the exit declaration "EXIT: <n>",
    #     printed by check_defects_v2.py as its last act, and <n> equals
    #     the real process exit code;
    #   - the line before it is CHECK COMPLETE;
    #   - the exit code is exactly 1 and RESULT: FAIL is present;
    #   - DEFECT PRESENT: False in the intended section.
    # Anything else with a nonzero exit is a crash, not a catch.
    count = ""
    lines = (out or "").splitlines()
    for line in lines:
        if "defects confirmed present" in line:
            count = line.split(":")[-1].strip()
    if code == 0:
        return False, "MISSED", count
    if has_crash_text(out, err) or err != "":
        return False, "CRASH", count
    declared = EXIT_DECL.match(lines[-1]) if lines else None
    if declared is None or int(declared.group(1)) != code:
        return False, "CRASH", count
    if len(lines) < 2 or lines[-2] != SENTINEL:
        return False, "CRASH", count
    if code != 1 or not has_result(out, "FAIL"):
        return False, "CRASH", count
    if defect_id is not None and not has_defect(out, defect_id, False):
        return False, "WRONG-SECTION", count
    return True, "caught", count


def main():
    print("MSTAR_REPAIR_CONTROL_02")
    print("=" * 78)
    print("Each repair must make check_defects_v2.py fail cleanly:")
    print("exit 1, an explicit FAIL verdict, DEFECT PRESENT: False in the")
    print("repaired section, CHECK COMPLETE, an empty stderr, and a final")
    print("stdout line EXIT: 1 that equals the real exit code.")
    print("A crash anywhere is a failed control, not a catch.")

    failures = 0

    # ------------------------------------------------------------------ baseline
    with tempfile.TemporaryDirectory() as root:
        script = build(root)
        code, out, err = run(script)
        baseline_ok = baseline_pass(code, out, err)
        bad_pass = out.replace("RESULT: PASS", "warning: RESULT: PASS was expected")
        if baseline_pass(code, bad_pass, err):
            failures += 1
            print("FAIL: warning-only baseline was accepted")
        else:
            print("warning-only baseline rejected")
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
            code, out, err = run(script)
            caught, status, count = classify(code, out, err, name)
            print(f"  {name:<12} {description:<46} {status:<13} ({count})")
            if not caught:
                failures += 1

    # ------------------------------------------------------------------ crash rejection
    print("\ncrash rejection, an exception must not count as a catch:")
    cases = (
        ("crash before FAIL after C1-qualify", inject_crash_before_fail),
        ("crash after FAIL after C1-qualify", inject_crash_after_fail),
    )
    for label, inject in cases:
        with tempfile.TemporaryDirectory() as root:
            script = build(root)
            # Apply a real repair so the checker would have failed cleanly.
            for relative, old, new in REPAIRS[2][2]:  # C1-qualify
                edit(root, relative, old, new)
            inject(script)
            code, out, err = run(script)
            caught, status, count = classify(code, out, err, "C1-qualify")
            if caught:
                failures += 1
                print(f"  {label:<42} MISCOUNTED as caught ({count})")
            else:
                print(f"  {label:<42} rejected     ({status}, exit {code})")

    print("\nfatal exit after CHECK COMPLETE, must not count as a catch:")
    for kind in FATAL_AFTER_SENTINEL:
        with tempfile.TemporaryDirectory() as root:
            script = build(root)
            for relative, old, new in REPAIRS[2][2]:  # C1-qualify
                edit(root, relative, old, new)
            inject_fatal_after_sentinel(script, kind)
            code, out, err = run(script)
            caught, status, count = classify(code, out, err, "C1-qualify")
            stderr_note = "stderr text" if err else "stderr empty"
            label = f"fatal after sentinel: {kind}"
            if caught:
                failures += 1
                print(f"  {label:<48} MISCOUNTED as caught ({count})")
            else:
                print(f"  {label:<48} rejected     ({status}, exit {code}, {stderr_note})")

    transcript = "C1  planted control\n    DEFECT PRESENT: False\nRESULT: FAIL\nCHECK COMPLETE\nEXIT: 1\n"
    variants = (
        ("standalone markers", transcript, True),
        ("warning-only FAIL", transcript.replace("RESULT: FAIL", "warning: RESULT: FAIL was expected"), False),
        ("warning-only defect", transcript.replace("DEFECT PRESENT: False",
                                                   "warning: DEFECT PRESENT: False was expected"), False),
    )
    print("\ntranscript controls, warnings must not act as verdicts:")
    for label, output, expected in variants:
        caught, status, _ = classify(1, output, "", "C1-qualify")
        print(f"  {label:<34} {status}")
        if caught != expected:
            failures += 1

    # ------------------------------------------------------------------ verdict
    print("\n" + "=" * 78)
    print(f"repairs tested: {len(REPAIRS)}, failures: {failures}")
    ok = failures == 0
    print("RESULT: PASS" if ok else "RESULT: FAIL")
    print("PASS means every minimal repair makes the v2 defect check fail cleanly,")
    print("and a crash before or after the FAIL line, or a fatal exit after")
    print("CHECK COMPLETE, is a failed control, not a catch.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
