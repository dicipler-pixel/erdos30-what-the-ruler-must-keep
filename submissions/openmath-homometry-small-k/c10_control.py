# SCRIPT: C10_CONTROL_01
#
# The negative control for check_c10.py, and for the rule that decides what counts
# as a caught repair. Five cases, each run as its own process:
#
#   1. the merged text, the real checker           -> a clean pass (exit 0, RESULT: PASS,
#                                                     DEFECT PRESENT: True, sentinel last)
#   2. the sentence repaired, the real checker     -> a clean failure, counted as a catch
#   3. a crash before the RESULT line              -> NOT a catch
#   4. a crash after the CHECK COMPLETE sentinel    -> NOT a catch
#   5. a checker that never detects anything       -> must not pass case 1
#
# Cases 3 and 4 both exit 1, so an `exit code != 0` rule records them as catches.
# They are crashes: they carry a traceback and, in case 3, no sentinel. The rule
# used here requires exit exactly 1, a RESULT: FAIL line, DEFECT PRESENT: False,
# CHECK COMPLETE as the last line of stdout, and no traceback on either stream.
# The "naive" column below is printed so the difference is visible rather than
# claimed.
#
# Run:  python3 c10_control.py
# Output committed beside this file as c10_control.out.

import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
TARGET = os.path.join(REPO, "submissions", "openmath-homometry-small-k", "README.md")
CHECKER = os.path.join(HERE, "check_c10.py")
TMP = os.path.join(HERE, "c10_control_tmp")

SENTENCE = ("The five-mark reconstruction is Claude's, given in review of"
            " `submissions/openmath-split-class-span/`")

CORRECTED = ("The five-mark reconstruction reached this lane in a message during"
             " review of `submissions/openmath-split-class-span/`; the repository"
             " records no author for it.")

TRACEBACK = "Traceback (most recent call last)"


def run(script, target):
    return subprocess.run([sys.executable, script, "--text", target],
                          capture_output=True, text=True)


def last_line(text):
    lines = text.strip().splitlines()
    return lines[-1].strip() if lines else ""


def clean_pass(r):
    return (r.returncode == 0 and "RESULT: PASS" in r.stdout
            and "DEFECT PRESENT: True" in r.stdout
            and last_line(r.stdout) == "CHECK COMPLETE"
            and TRACEBACK not in r.stdout and TRACEBACK not in r.stderr)


def strict_catch(r):
    return (r.returncode == 1
            and "RESULT: FAIL" in r.stdout
            and "DEFECT PRESENT: False" in r.stdout
            and last_line(r.stdout) == "CHECK COMPLETE"
            and TRACEBACK not in r.stdout and TRACEBACK not in r.stderr)


def naive_catch(r):
    return r.returncode != 0


def write(path, text):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def variant(name, mutate):
    with open(CHECKER, encoding="utf-8") as handle:
        source = handle.read()
    return write(os.path.join(TMP, name), mutate(source))


def main():
    if not os.path.isfile(TARGET):
        print("c10_control: the merged README is not at " + TARGET)
        return 2
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)

    with open(TARGET, encoding="utf-8") as handle:
        merged = handle.read()
    if SENTENCE not in merged:
        print("c10_control: the merged README no longer carries the sentence, so")
        print("there is nothing for the control to repair. Update the record.")
        shutil.rmtree(TMP, ignore_errors=True)
        return 2

    repaired_path = write(os.path.join(TMP, "repaired.md"),
                          merged.replace(SENTENCE, CORRECTED))
    merged_path = write(os.path.join(TMP, "merged.md"), merged)

    result_marker = "    emit_result(present)\n"
    sentinel_marker = '    emit_result(present)\n    print("CHECK COMPLETE")\n'

    def crash_before(source):
        assert source.count(result_marker) == 1
        return source.replace(
            result_marker,
            '    raise RuntimeError("crash before the RESULT line")\n' + result_marker)

    def crash_after(source):
        assert source.count(sentinel_marker) == 1
        return source.replace(
            sentinel_marker,
            sentinel_marker + '    raise RuntimeError("crash after CHECK COMPLETE")\n')

    def never_detects(source):
        assert source.count("    present = SENTENCE in text\n") == 1
        return source.replace("    present = SENTENCE in text\n",
                              "    present = False\n    _ = text\n")

    before = variant("crash_before.py", crash_before)
    after = variant("crash_after.py", crash_after)
    blunt = variant("never_detects.py", never_detects)

    print("C10_CONTROL_01")
    print("=" * 78)
    print("Five cases on the C10 detector. Cases 3 and 4 exit 1, so an exit-code")
    print("rule counts them as catches; they are crashes, not verdicts.")
    print()

    failures = []

    print("1. the merged text, the real checker")
    r = run(CHECKER, merged_path)
    ok = clean_pass(r)
    print("   exit %d, RESULT: PASS %s, DEFECT PRESENT: True %s, last line %r"
          % (r.returncode, "RESULT: PASS" in r.stdout,
             "DEFECT PRESENT: True" in r.stdout, last_line(r.stdout)))
    print("   clean pass: %s   (must be True: the record still describes the tree)" % ok)
    failures += [] if ok else ["1"]

    print()
    print("2. the sentence repaired, the real checker")
    r = run(CHECKER, repaired_path)
    ok = strict_catch(r)
    print("   exit %d, RESULT: FAIL %s, DEFECT PRESENT: False %s, last line %r, traceback %s"
          % (r.returncode, "RESULT: FAIL" in r.stdout,
             "DEFECT PRESENT: False" in r.stdout, last_line(r.stdout),
             TRACEBACK in r.stdout or TRACEBACK in r.stderr))
    print("   caught: %s   naive exit-code rule: %s   (both must be True)" % (ok, naive_catch(r)))
    failures += [] if (ok and naive_catch(r)) else ["2"]

    print()
    print("3. a crash before the RESULT line, repair applied")
    r = run(before, repaired_path)
    print("   exit %d, RESULT: FAIL %s, traceback %s"
          % (r.returncode, "RESULT: FAIL" in r.stdout,
             TRACEBACK in r.stdout or TRACEBACK in r.stderr))
    print("   caught: %s   naive exit-code rule: %s   (must be False, True)"
          % (strict_catch(r), naive_catch(r)))
    failures += [] if (not strict_catch(r) and naive_catch(r)) else ["3"]

    print()
    print("4. a crash after the CHECK COMPLETE sentinel, repair applied")
    r = run(after, repaired_path)
    print("   exit %d, RESULT: FAIL %s, sentinel last %s, traceback %s"
          % (r.returncode, "RESULT: FAIL" in r.stdout,
             last_line(r.stdout) == "CHECK COMPLETE",
             TRACEBACK in r.stdout or TRACEBACK in r.stderr))
    print("   caught: %s   naive exit-code rule: %s   (must be False, True)"
          % (strict_catch(r), naive_catch(r)))
    failures += [] if (not strict_catch(r) and naive_catch(r)) else ["4"]

    print()
    print("5. a checker that never detects anything, on the merged text")
    r = run(blunt, merged_path)
    print("   exit %d, clean pass: %s   (must be False: a checker that always fails"
          % (r.returncode, clean_pass(r)))
    print("   must also fail case 1, which is what case 1 tests)")
    failures += [] if not clean_pass(r) else ["5"]

    shutil.rmtree(TMP, ignore_errors=True)

    print()
    print("=" * 78)
    print("cases: 5, failures: %d" % len(failures))
    print("RESULT: PASS" if not failures else "RESULT: FAIL")
    print("PASS means the real checker passes the merged text and catches the repair,")
    print("and that neither crash and neither blunt checker is counted as a catch.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
