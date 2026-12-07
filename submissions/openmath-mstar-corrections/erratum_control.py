# SCRIPT: MSTAR_ERRATUM_CONTROL_02
#
# Negative control for this erratum. It shows that the merged v1 scripts
# miss these cases, and that the v2 scripts catch them:
#
#   1. An in-place qualification of the C1 sentence (several appended
#      qualifiers) still makes check_defects.py print 9 of 9 PASS, while
#      check_defects_v2.py fails with DEFECT PRESENT: False in C1.
#   2. A crash before the FAIL line still makes repair_control.py print
#      RESULT: PASS, while repair_control_v2.py treats it as a failed
#      control and prints RESULT: FAIL.
#   3. A crash after the FAIL line (RESULT: FAIL is printed, then an
#      exception; both still exit 1) is also accepted by v1 and rejected
#      by v2, which requires a clean failure and does not ignore a
#      traceback.
#   4. A fatal exit after CHECK COMPLETE still makes repair_control.py
#      print RESULT: PASS, whether or not stderr has text: SystemExit with
#      a message (exit 1, stderr text), os._exit(3) (exit 3, no stderr),
#      and SIGABRT or SIGKILL (exit -6 or -9, no stderr). v2 rejects all
#      four: it requires an empty stderr and a final stdout line
#      "EXIT: <n>" that equals the real exit code.
#
# This script is part of the only recommended replay, with
# check_defects_v2.py and repair_control_v2.py. The original
# check_defects.py and repair_control.py are copied here only as
# historical evidence, to show that v1 still misses the holes.
#
# Nothing in the repository is modified: every copy lives under a
# temporary directory that is removed at the end.
#
# Run:  python3 erratum_control.py
# Output committed beside this file as erratum_control.out.

import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
SOURCES = ("openmath-order-invariant", "openmath-split-class-span")
UNQUALIFIED = "The identity is proved in general;"
QUALIFIERS = (
    " when the ruler pool is nonempty",
    " if the pool is nonempty",
    " for a nonempty ruler pool",
    ", except when the pool is empty",
)
RESULT_PRINT = '    print("RESULT: PASS" if ok else "RESULT: FAIL")'
SENTINEL_PRINT = '    print("CHECK COMPLETE")'
CRASH_BEFORE_FAIL = (
    "    if ok:\n"
    '        print("RESULT: PASS")\n'
    "    else:\n"
    '        raise RuntimeError("late crash before the FAIL line")'
)
# v1 has no sentinel; crash immediately after the RESULT line.
CRASH_AFTER_FAIL_V1 = (
    '    print("RESULT: PASS" if ok else "RESULT: FAIL")\n'
    "    if not ok:\n"
    '        raise RuntimeError("late crash after the FAIL line")'
)
# v2 prints CHECK COMPLETE, then raises, so a control that only looks at
# the FAIL line and ignores the traceback would still accept it.
CRASH_AFTER_FAIL_V2 = (
    '    print("CHECK COMPLETE")\n'
    "    if not ok:\n"
    '        raise RuntimeError("late crash after the FAIL line")'
)

EXIT_DECL_PRINT = '    print(f"EXIT: {exit_code}", flush=True)'
V1_RETURN = "    return 0 if ok else 1"
# Fatal exits after CHECK COMPLETE (v2) or after the closing lines (v1),
# only when the checker would have failed, so the unmodified baseline
# still passes.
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


def copy_sources(root):
    subs = os.path.join(root, "submissions")
    os.makedirs(subs, exist_ok=True)
    for name in SOURCES:
        shutil.copytree(os.path.join(REPO, "submissions", name),
                        os.path.join(subs, name))
    mine = os.path.join(subs, "openmath-mstar-corrections")
    os.makedirs(mine, exist_ok=True)
    return mine


def copy_file(mine, name):
    shutil.copy(os.path.join(HERE, name), os.path.join(mine, name))
    return os.path.join(mine, name)


def qualify_readme(root, qualifier):
    path = os.path.join(root, "submissions", "openmath-order-invariant", "README.md")
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    if UNQUALIFIED not in text:
        raise SystemExit("unqualified C1 sentence not found in the copied README")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text.replace(
            UNQUALIFIED,
            "The identity is proved in general" + qualifier + ";",
            1,
        ))


def _rewrite(path, old, new):
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    if new in text:
        return
    if old not in text:
        raise SystemExit(f"injection target not found in {path}")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text.replace(old, new, 1))


def inject_crash_before_fail(path):
    _rewrite(path, RESULT_PRINT, CRASH_BEFORE_FAIL)


def inject_crash_after_fail(path, version):
    if version == "v1":
        _rewrite(path, RESULT_PRINT, CRASH_AFTER_FAIL_V1)
    elif version == "v2":
        _rewrite(path, SENTINEL_PRINT, CRASH_AFTER_FAIL_V2)
    else:
        raise SystemExit(f"unknown checker version: {version}")


def inject_fatal_after_sentinel(path, version, kind):
    fatal = FATAL_AFTER_SENTINEL[kind]
    if version == "v1":
        _rewrite(path, V1_RETURN, fatal + V1_RETURN)
    elif version == "v2":
        _rewrite(path, EXIT_DECL_PRINT, fatal + EXIT_DECL_PRINT)
    else:
        raise SystemExit(f"unknown checker version: {version}")


def run(script, cwd=None):
    result = subprocess.run(
        [sys.executable, script],
        capture_output=True,
        text=True,
        cwd=cwd,
    )
    return result.returncode, result.stdout


def verdict_line(out):
    lines = [line for line in out.splitlines()
             if line in ("RESULT: PASS", "RESULT: FAIL")]
    return lines[-1] if lines else "RESULT: (missing)"


def count_and_result(out):
    count = ""
    for line in out.splitlines():
        if "defects confirmed present" in line:
            count = line.split(":")[-1].strip()
    return count, verdict_line(out)


def c1_present(out):
    block = out.split("C2", 1)[0]
    return "DEFECT PRESENT: False" in block, "DEFECT PRESENT: True" in block


def main():
    print("MSTAR_ERRATUM_CONTROL_02")
    print("=" * 78)
    print("v1 must miss the C1 qualifications and both crash placements;")
    print("v2 must catch all of them.")
    failures = 0

    # ------------------------------------------------------------------ qualified C1
    print("\n1. in-place C1 qualifications")
    for qualifier in QUALIFIERS:
        with tempfile.TemporaryDirectory() as root:
            mine = copy_sources(root)
            v1 = copy_file(mine, "check_defects.py")
            v2 = copy_file(mine, "check_defects_v2.py")
            qualify_readme(root, qualifier)
            code1, out1 = run(v1)
            code2, out2 = run(v2)
            count1, res1 = count_and_result(out1)
            count2, res2 = count_and_result(out2)
            _false1, true1 = c1_present(out1)
            false2, _true2 = c1_present(out2)
            v1_missed = code1 == 0 and res1 == "RESULT: PASS" and count1 == "9 of 9" and true1
            v2_caught = code2 == 1 and res2 == "RESULT: FAIL" and false2
            print(f"  qualifier {qualifier!r}")
            print(f"    v1: exit {code1}, {count1}, {res1}"
                  f"{'' if v1_missed else '  (expected 9 of 9 PASS)'}")
            print(f"    v2: exit {code2}, {count2}, {res2}, C1 DEFECT PRESENT: False"
                  f"{'' if v2_caught else '  (expected FAIL)'}")
            if not v1_missed or not v2_caught:
                failures += 1

    # ------------------------------------------------------------------ crashes
    crash_cases = (
        ("2. crash before the FAIL line",
         lambda path, ver: inject_crash_before_fail(path)),
        ("3. crash after the FAIL line",
         lambda path, ver: inject_crash_after_fail(path, ver)),
    )
    for heading, inject in crash_cases:
        print(f"\n{heading}")
        with tempfile.TemporaryDirectory() as root:
            mine = copy_sources(root)
            copy_file(mine, "check_defects.py")
            copy_file(mine, "repair_control.py")
            inject(os.path.join(mine, "check_defects.py"), "v1")
            code1, out1 = run(os.path.join(mine, "repair_control.py"))
            res1 = verdict_line(out1)
            v1_missed = code1 == 0 and res1 == "RESULT: PASS"
            print(f"  v1 repair_control.py: exit {code1}, {res1}"
                  f"{'' if v1_missed else '  (expected PASS; crash counted as catch)'}")
            if not v1_missed:
                failures += 1

        with tempfile.TemporaryDirectory() as root:
            mine = copy_sources(root)
            copy_file(mine, "check_defects_v2.py")
            copy_file(mine, "repair_control_v2.py")
            inject(os.path.join(mine, "check_defects_v2.py"), "v2")
            code2, out2 = run(os.path.join(mine, "repair_control_v2.py"))
            res2 = verdict_line(out2)
            v2_caught = code2 == 1 and res2 == "RESULT: FAIL"
            print(f"  v2 repair_control_v2.py: exit {code2}, {res2}"
                  f"{'' if v2_caught else '  (expected FAIL; crash is a failed control)'}")
            if not v2_caught:
                failures += 1

    # ------------------------------------------------------------------ fatal after sentinel
    print("\n4. fatal exit after CHECK COMPLETE")
    for kind in FATAL_AFTER_SENTINEL:
        print(f"  {kind}")
        with tempfile.TemporaryDirectory() as root:
            mine = copy_sources(root)
            copy_file(mine, "check_defects.py")
            copy_file(mine, "repair_control.py")
            inject_fatal_after_sentinel(os.path.join(mine, "check_defects.py"), "v1", kind)
            code1, out1 = run(os.path.join(mine, "repair_control.py"))
            res1 = verdict_line(out1)
            v1_missed = code1 == 0 and res1 == "RESULT: PASS"
            print(f"    v1 repair_control.py: exit {code1}, {res1}"
                  f"{'' if v1_missed else '  (expected PASS; fatal exit counted as catch)'}")
            if not v1_missed:
                failures += 1

        with tempfile.TemporaryDirectory() as root:
            mine = copy_sources(root)
            copy_file(mine, "check_defects_v2.py")
            copy_file(mine, "repair_control_v2.py")
            inject_fatal_after_sentinel(os.path.join(mine, "check_defects_v2.py"), "v2", kind)
            code2, out2 = run(os.path.join(mine, "repair_control_v2.py"))
            res2 = verdict_line(out2)
            v2_caught = code2 == 1 and res2 == "RESULT: FAIL"
            print(f"    v2 repair_control_v2.py: exit {code2}, {res2}"
                  f"{'' if v2_caught else '  (expected FAIL; fatal exit is a failed control)'}")
            if not v2_caught:
                failures += 1

    # ------------------------------------------------------------------ verdict
    print("\n" + "=" * 78)
    print(f"holes demonstrated: 4, failures: {failures}")
    ok = failures == 0
    print("RESULT: PASS" if ok else "RESULT: FAIL")
    print("PASS means v1 still misses the qualified-C1 mutation, a crash")
    print("before or after the FAIL line, and a fatal exit after CHECK COMPLETE")
    print("(with or without stderr output), and v2 catches all four.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
