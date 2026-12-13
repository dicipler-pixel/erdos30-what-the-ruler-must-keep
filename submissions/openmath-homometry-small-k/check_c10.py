# SCRIPT: C10_CHECK_01
#
# C10 of the m* corrections pack: the credit line in
# submissions/openmath-homometry-small-k/README.md names an author the repository
# does not record.
#
# This file detects C10 and nothing else. The other nine defects, and the repair
# control for the pack as a whole, live in submissions/openmath-mstar-corrections/
# and are repaired there by ERRATUM.md, check_defects_v2.py and repair_control_v2.py
# (pull request #44). This folder does not restate them.
#
# The script asserts the defect is STILL PRESENT in the merged text, and says so
# out loud. While the sentence is there it exits 0 with `RESULT: PASS` and
# `DEFECT PRESENT: True`. If the sentence has been corrected it exits 1 with
# `RESULT: FAIL` and `DEFECT PRESENT: False`, which means this record has gone
# stale and must be updated rather than trusted.
#
# Both outcomes end with two lines: `CHECK COMPLETE`, then `EXIT: <n>` where <n> is
# the code this program is about to return. Nothing is ever written to stderr. That
# is what lets a caller tell a clean verdict from a crash. An exception, a
# SystemExit and a fatal signal all end the process too, and they can leave the same
# verdict lines behind; they differ in the exit code, in the declaration, and in
# stderr. A caller should require all three: empty stderr, `CHECK COMPLETE` as the
# second-to-last line, and `EXIT: <n>` as the last, with <n> the real exit code.
#
# Run:  python3 check_c10.py                  the merged text
#       python3 check_c10.py --text FILE      any copy, which c10_control.py uses
#
# Output committed beside this file as receipt_c10.out.

import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
TARGET = os.path.join(REPO, "submissions", "openmath-homometry-small-k", "README.md")

# The sentence as merged at 7e3c7d9, wrapped here exactly as the file wraps it.
SENTENCE = ("The five-mark reconstruction is Claude's, given in review of"
            " `submissions/openmath-split-class-span/`")


def emit_result(present):
    print("RESULT: " + ("PASS" if present else "FAIL"))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Detect C10 in a README copy.")
    parser.add_argument("--text", default=TARGET,
                        help="README to test (default: the merged submission)")
    args = parser.parse_args(argv)

    rel = os.path.relpath(os.path.abspath(args.text), REPO)
    print("C10_CHECK_01")
    print("=" * 78)
    print()
    print("C10  the credit line names an author the repository does not record")
    print("    file: " + rel)

    try:
        with open(args.text, encoding="utf-8") as handle:
            text = handle.read()
    except OSError as exc:
        # A missing or unreadable file is not a repair, so this deliberately does
        # not print DEFECT PRESENT: False.
        print("    cannot be read: " + str(exc))
        print("RESULT: FAIL")
        print("CHECK COMPLETE")
        return 1

    present = SENTENCE in text
    print("    the sentence that names an author is present: " + str(present))
    print("    This check tests the text and only the text. The provenance of the")
    print("    credit line — why no such author is recorded anywhere — is in")
    print("    ERRATUM.md in this folder, which is a reading with its own date, not a")
    print("    mechanical check and not part of this receipt.")
    # The verdict is a standalone line, tagged with the section id, and it is the
    # only line a caller may read as this section's verdict. A bare
    # "DEFECT PRESENT:" string elsewhere in the transcript is not a verdict.
    print("C10  VERDICT: DEFECT PRESENT: " + str(present))
    print()
    print("=" * 78)
    print("defects confirmed present: %d of 1" % (1 if present else 0))
    emit_result(present)
    print("CHECK COMPLETE")
    code = 0 if present else 1
    print("EXIT: %d" % code)
    return code


if __name__ == "__main__":
    sys.exit(main())
