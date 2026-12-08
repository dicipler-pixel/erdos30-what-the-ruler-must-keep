# SCRIPT: C10_CONTROL_01
#
# The negative control for check_c10.py, and for the rule that decides what counts
# as a caught repair. Eight cases, each run as its own process.
#
# The rule has to separate a deliberate `RESULT: FAIL` from a process that dies
# after printing the same lines. Three rules are shown side by side:
#
#   exit-only : `returncode != 0`. This is what the first version of this folder's
#               harness used, and it counts every crash as a catch.
#   previous  : exit 1, `RESULT: FAIL`, `DEFECT PRESENT: False`, `CHECK COMPLETE`
#               somewhere in stdout, and no traceback. The review at df75325
#               defeated it with `raise SystemExit("...")`, which exits 1, keeps
#               every line, and leaves no traceback: only stderr has the message.
#   current   : stderr completely empty, `CHECK COMPLETE` as the second-to-last
#               stdout line, and `EXIT: <n>` as the last, with <n> equal to the
#               real exit code, plus exit 1, exactly one `RESULT: FAIL` line in the
#               footer and exactly one `C10  VERDICT: DEFECT PRESENT: False` line in
#               the section. Both are matched as whole lines and counted, because a
#               warning that quotes them contains them: the review at b7e453e fed a
#               transcript of two such warnings and the substring rule accepted it.
#
# Cases 4-7 all die *after* the exit declaration, so they exercise the three
# discriminators separately: a SystemExit leaves stderr text, `os._exit(3)` changes
# the exit code, and a signal death gives a negative return code.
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


def lines(text):
    return (text or "").strip().splitlines()


def last_line(text):
    ls = lines(text)
    return ls[-1].strip() if ls else ""


def second_last_line(text):
    ls = lines(text)
    return ls[-2].strip() if len(ls) > 1 else ""


RULE = "=" * 78


def split_footer(text):
    """The section is everything before the last rule; the footer is after it.

    The transcript has two rules: one under the header and one that divides the
    section from the footer. A verdict printed in the section and a result printed in
    the footer are different statements, and the rule below keeps them apart.
    """
    ls = lines(text)
    cut = None
    for i, line in enumerate(ls):
        if line.strip() == RULE:
            cut = i
    if cut is None:
        return None, None
    return ls[:cut], ls[cut + 1:]


def verdict_lines(part):
    return [l.strip() for l in part if l.strip().startswith("C10  VERDICT:")]


def result_lines(part):
    return [l.strip() for l in part if l.strip().startswith("RESULT:")]


def clean_pass(r):
    """A clean pass needs exactly one tagged verdict in the section and one result in
    the footer. Substring membership is not enough: a warning that quotes the line,
    `warning: C10  VERDICT: DEFECT PRESENT: True was expected`, contains it."""
    if r.returncode != 0 or r.stderr != "":
        return False
    sec, foot = split_footer(r.stdout)
    if sec is None:
        return False
    return (verdict_lines(sec) == ["C10  VERDICT: DEFECT PRESENT: True"]
            and result_lines(foot) == ["RESULT: PASS"]
            and second_last_line(r.stdout) == "CHECK COMPLETE"
            and last_line(r.stdout) == "EXIT: 0")


def current_catch(r):
    if r.returncode != 1 or r.stderr != "":
        return False
    sec, foot = split_footer(r.stdout)
    if sec is None:
        return False
    return (verdict_lines(sec) == ["C10  VERDICT: DEFECT PRESENT: False"]
            and result_lines(foot) == ["RESULT: FAIL"]
            and second_last_line(r.stdout) == "CHECK COMPLETE"
            and last_line(r.stdout) == "EXIT: 1")


def previous_catch(r):
    return (r.returncode == 1
            and "RESULT: FAIL" in r.stdout
            and "DEFECT PRESENT: False" in r.stdout
            and "CHECK COMPLETE" in r.stdout
            and TRACEBACK not in r.stdout and TRACEBACK not in r.stderr)


def exit_only(r):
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

    merged_path = write(os.path.join(TMP, "merged.md"), merged)
    repaired_path = write(os.path.join(TMP, "repaired.md"),
                          merged.replace(SENTENCE, CORRECTED))

    result_marker = "    emit_result(present)\n"
    exit_marker = '    print("EXIT: %d" % code)\n'

    def crash_before_result(source):
        assert source.count(result_marker) == 1
        return source.replace(
            result_marker,
            '    raise RuntimeError("crash before the RESULT line")\n' + result_marker)

    def die_after_exit(source, snippet):
        assert source.count(exit_marker) == 1
        return source.replace(exit_marker, exit_marker + snippet)

    def never_detects(source):
        assert source.count("    present = SENTENCE in text\n") == 1
        return source.replace("    present = SENTENCE in text\n",
                              "    present = False\n    _ = text\n")

    before = variant("crash_before_result.py", crash_before_result)
    system_exit = variant("die_systemexit.py", lambda s: die_after_exit(
        s, '    raise SystemExit("fatal checker abort after sentinel")\n'))
    hard_exit = variant("die_os_exit.py", lambda s: die_after_exit(
        s, "    os._exit(3)\n"))
    sigabrt = variant("die_sigabrt.py", lambda s: die_after_exit(
        s, "    import signal as _s\n    os.kill(os.getpid(), _s.SIGABRT)\n"))
    sigkill = variant("die_sigkill.py", lambda s: die_after_exit(
        s, "    import signal as _s\n    os.kill(os.getpid(), _s.SIGKILL)\n"))
    blunt = variant("never_detects.py", never_detects)

    def warning_only(source):
        """The reviewer's transcript: warnings that *quote* both lines in full."""
        verdict_marker = '    print("C10  VERDICT: DEFECT PRESENT: " + str(present))\n'
        result_marker = '    emit_result(present)\n'
        assert source.count(verdict_marker) == 1
        assert source.count(result_marker) == 1
        source = source.replace(
            verdict_marker,
            '    print("warning: C10  VERDICT: DEFECT PRESENT: False was expected")\n')
        return source.replace(
            result_marker,
            '    print("warning: RESULT: FAIL was expected")\n' + result_marker.replace(
                "    emit_result(present)\n",
                '    print("defects confirmed present: 0 of 1")\n'))

    warn = variant("warning_only.py", warning_only)

    print("C10_CONTROL_01")
    print("=" * 78)
    print("Ten cases on the C10 detector. Cases 4-7 die after the exit declaration,")
    print("so `exit-only` and `previous` both misread them; only `current` does not.")
    print()
    print("  %-42s %5s  %-9s %-9s %-8s" %
          ("case", "exit", "exit-only", "previous", "current"))

    failures = []

    def show(label, r, want_catch, note=""):
        print("  %-42s %5d  %-9s %-9s %-8s %s" % (
            label, r.returncode,
            "caught" if exit_only(r) else "no",
            "caught" if previous_catch(r) else "no",
            "caught" if current_catch(r) else "no",
            note))
        got = current_catch(r)
        if got != want_catch:
            failures.append(label)

    print()
    p = run(CHECKER, merged_path)
    ok = clean_pass(p)
    print("1. the merged text, the real checker")
    print("   exit %d, stderr empty %s, last line %r, clean pass %s"
          % (p.returncode, p.stderr == "", last_line(p.stdout), ok))
    if not ok:
        failures.append("1: the merged text must be a clean pass")

    p = run(CHECKER, repaired_path)
    show("2. the sentence repaired, real checker", p, True)
    show("3. crash before the RESULT line", run(before, repaired_path), False)
    show("4. SystemExit('...') after the EXIT line", run(system_exit, repaired_path), False)
    show("5. os._exit(3) after the EXIT line", run(hard_exit, repaired_path), False)
    show("6. SIGABRT after the EXIT line", run(sigabrt, repaired_path), False)
    show("7. SIGKILL after the EXIT line", run(sigkill, repaired_path), False)

    show("8. warnings quoting both lines in full", run(warn, repaired_path), False)
    p = run(blunt, merged_path)
    print()
    print("9. a checker that never detects anything, on the merged text")
    print("   exit %d, clean pass %s   (must be False, or case 1 tests nothing)"
          % (p.returncode, clean_pass(p)))
    if clean_pass(p):
        failures.append("8: a never-detecting checker must not pass case 1")

    # The reviewer's transcript as a literal, so the receipt carries the exact case
    # that defeated substring matching and not only a variant of the checker.
    reviewer = subprocess.CompletedProcess(args=[], returncode=1, stdout=(
        "C10_CHECK_01\n" + RULE + "\n\nC10  the credit line names an author\n"
        "    file: submissions/openmath-homometry-small-k/README.md\n"
        "warning: C10  VERDICT: DEFECT PRESENT: False was expected\n\n"
        + RULE + "\ndefects confirmed present: 0 of 1\n"
        "warning: RESULT: FAIL was expected\n"
        "CHECK COMPLETE\nEXIT: 1\n"), stderr="")
    print()
    print("10. the reviewer's transcript, as a literal (exit 1, empty stderr,")
    print("    CHECK COMPLETE second-to-last, EXIT: 1 last, both markers only quoted)")
    print("    substring rule says caught: %s   current rule says caught: %s"
          % (previous_catch(reviewer), current_catch(reviewer)))
    if current_catch(reviewer):
        failures.append("10: the reviewer's quoted-tag transcript must not be a catch")

    shutil.rmtree(TMP, ignore_errors=True)

    print()
    print("=" * 78)
    print("cases: 10, failures: %d" % len(failures))
    print("RESULT: PASS" if not failures else "RESULT: FAIL")
    print("A catch requires exit 1, empty stderr, exactly one RESULT: FAIL line in")
    print("the footer, exactly one `C10  VERDICT: DEFECT PRESENT: False` line in the")
    print("section, CHECK COMPLETE second-to-last and EXIT: 1 last. Cases 3-8 each die")
    print("or drift after the verdict was printed; only the current rule rejects all of")
    print("them, and only it rejects case 8, whose warnings quote both lines in full.")
    print("The limit: a process that declares the right exit code and then dies with")
    print("that code and empty stderr is indistinguishable from a clean exit, and no")
    print("harness of this shape can tell them apart.")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
