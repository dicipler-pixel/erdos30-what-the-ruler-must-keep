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


MUTATION_TITLE = "C1 mutation test (appended qualifiers must clear the unqualified sentence)"


def findings(out):
    """One section per defect and exactly one boolean marker in each."""
    seen = {}
    current = None
    mutation_seen = False
    for line in out.splitlines():
        stripped = line.strip()
        if stripped == MUTATION_TITLE:
            if mutation_seen:
                return None
            mutation_seen = True
            current = None
        elif heading := re.match(r"^C([0-9]+)\b", stripped):
            key = heading[1]
            if key not in "123456789" or len(key) != 1 or key in seen:
                return None
            seen[key] = None
            current = key
        elif stripped.startswith("="):
            current = None
        elif stripped.startswith("DEFECT PRESENT"):
            if current is None or seen[current] is not None:
                return None
            if stripped not in ("DEFECT PRESENT: True", "DEFECT PRESENT: False"):
                return None
            seen[current] = stripped == "DEFECT PRESENT: True"
    if len(seen) != 9 or None in seen.values():
        return None
    return seen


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


SUMMARY = "defects confirmed present in the merged files: "


def verified_count(out, section):
    """Derive the total from all nine findings, then check the unique summary."""
    if section is None:
        return None
    count = f"{sum(section.values())} of {len(section)}"
    summaries = [line for line in out.splitlines()
                 if "defects confirmed present" in line.casefold()]
    return count if summaries == [SUMMARY + count] else None


def baseline_pass(code, out, err):
    lines = out.splitlines()
    return (code == 0 and err == "" and not has_crash_text(out, err)
            and lines[-2:] == [SENTINEL, "EXIT: 0"]
            and has_result(out, "PASS")
            and verified_count(out, findings(out)) == "9 of 9")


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
    lines = (out or "").splitlines()
    section = findings(out or "")
    count = verified_count(out or "", section) or ""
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
    if section is None or defect_id is None or section.get(defect_id.split("-")[0][1:]) is not False:
        return False, "WRONG-SECTION", count
    if not count:
        return False, "BAD-COUNT", count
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
        baseline = out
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

    # Start with a complete, valid baseline, then change only C1 and the verdict.
    transcript = (baseline.replace("DEFECT PRESENT: True", "DEFECT PRESENT: False", 1)
                  .replace("9 of 9", "8 of 9").replace("RESULT: PASS", "RESULT: FAIL")
                  .replace("EXIT: 0", "EXIT: 1"))
    print("\nsection controls, a second or missing finding invalidates the transcript:")
    for label, transform in (
        ("contrary C1", lambda x: x.replace("C2  the final verdict",
            "C1  contrary\n    DEFECT PRESENT: True\nC2  the final verdict")),
        ("duplicate C1", lambda x: x.replace("C2  the final verdict",
            "C1  contrary\n    DEFECT PRESENT: False\nC2  the final verdict")),
        ("duplicate C2 marker", lambda x: x.replace("C3  the erratum",
            "    DEFECT PRESENT: True\nC3  the erratum")),
        ("missing C9", lambda x: x.replace("C9  the fixed-N", "missing C9  the fixed-N")),
        ("mutation marker", lambda x: x.replace(MUTATION_TITLE,
            MUTATION_TITLE + "\n    DEFECT PRESENT: False")),
    ):
        bad_baseline, bad_transcript = transform(baseline), transform(transcript)
        if (baseline_pass(0, bad_baseline, "") or
                classify(1, bad_transcript, "", "C1-qualify")[0]):
            print(f"  FAIL {label}")
            failures += 1
        else:
            print(f"  {label}: rejected in baseline and repair")
    print("\nsummary controls, totals must agree with all nine findings:")
    for source, total, accepts in (
        (baseline, 9, lambda text: baseline_pass(0, text, "")),
        (transcript, 8, lambda text: classify(1, text, "", "C1-qualify")[0]),
    ):
        original = SUMMARY + f"{total} of 9"
        for label, replacement in (
            ("missing", ""),
            ("repeated", original + "\n" + original),
            ("contradictory", original + "\n" + SUMMARY + "7 of 9"),
            ("mismatched", SUMMARY + f"{17 - total} of 9"),
            ("malformed", "warning: " + original),
        ):
            accepted = accepts(source.replace(original, replacement))
            print(f"  {total} findings true, {label} summary: "
                  f"{'FAIL' if accepted else 'rejected'}")
            failures += int(accepted)
    double = transcript.replace("DEFECT PRESENT: True", "DEFECT PRESENT: False", 1)
    double = double.replace(SUMMARY + "8 of 9", SUMMARY + "7 of 9")
    for target in ("C1-qualify", "C2"):
        ok = classify(1, double, "", target) == (True, "caught", "7 of 9")
        print(f"  double repair {target}: {'caught' if ok else 'FAIL'}")
        failures += int(not ok)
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
