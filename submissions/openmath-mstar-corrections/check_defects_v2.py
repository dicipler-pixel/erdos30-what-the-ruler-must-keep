# SCRIPT: MSTAR_DEFECT_CHECK_02
#
# Corrected checker for the nine merged m* defects. This is the recommended
# checker. The original check_defects.py is kept byte-identical to main as
# historical evidence only and must not be run or copied as the checker.
#
# The v1 C1 test is a prefix match on "The identity is proved in general",
# so an in-place qualification such as "The identity is proved in general
# when the ruler pool is nonempty;" still reports the defect present and
# prints 9 of 9 PASS. This version requires the complete unqualified
# sentence, including the semicolon, and rejects a list of appended
# qualifiers in a mutation test before it will pass.
#
# Run:  python3 check_defects_v2.py
# Output committed beside this file as receipt_v2.out.

import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
OI = os.path.join(REPO, "submissions", "openmath-order-invariant")
SCS = os.path.join(REPO, "submissions", "openmath-split-class-span")

# The cited C1 sentence at openmath-order-invariant/README.md:119.
# The trailing semicolon is part of the sentence: anything inserted before
# it is a qualification, not the claim this folder recorded.
UNQUALIFIED_C1 = "The identity is proved in general;"

# Appended qualifiers used in the mutation test. Each is inserted before
# the semicolon of the cited sentence. The detector must treat every one
# as clearing the unqualified claim.
C1_QUALIFIERS = (
    " when the ruler pool is nonempty",
    " if the pool is nonempty",
    " for a nonempty ruler pool",
    ", except when the pool is empty",
)


def read(folder, name):
    with open(os.path.join(folder, name), encoding="utf-8") as handle:
        return handle.read()


def load(path, alias):
    spec = importlib.util.spec_from_file_location(alias, path)
    module = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(module)
    return module


def carries_unqualified_c1(text):
    return UNQUALIFIED_C1 in text


def main():
    oi = load(os.path.join(OI, "order_invariant.py"), "oi")
    scs = load(os.path.join(SCS, "split_classes.py"), "scs")
    oi_readme = read(OI, "README.md")
    oi_erratum = read(OI, "ERRATUM.md")
    oi_receipt = read(OI, "receipt.out")
    scs_readme = read(SCS, "README.md")
    scs_script = read(SCS, "split_classes.py")
    scs_receipt = read(SCS, "receipt.out")

    print("MSTAR_DEFECT_CHECK_02")
    print("=" * 78)
    found = 0
    total = 9

    # ------------------------------------------------------------------ C1
    print("\nC1  the maximum identity omits the nonempty-ruler hypothesis")
    A, D = (0, 1, 2), 2
    literal = oi.m_star_literal(A, [], D)
    try:
        oi.m_star_maximum(A, [], D)
        raised = "no exception"
    except ValueError as exc:
        raised = f"ValueError: {exc}"
    claims_general = carries_unqualified_c1(oi_readme)
    print(f"    at (3,2) the ruler pool is empty; the definition gives m* = {literal}")
    print(f"    order_invariant.m_star_maximum raises: {raised}")
    print(f"    README still carries {UNQUALIFIED_C1!r}: {claims_general}")
    c1 = literal == 1 and "ValueError" in raised and claims_general
    found += c1
    print(f"    DEFECT PRESENT: {c1}")

    # ------------------------------------------------------------------ C2
    print("\nC2  the final verdict still asserts a bound of 3 that 24 non-rulers exceed")
    sp, counts = scs.find_splits(6, 17)
    rulers = counts["ruler_marks"]
    pairs = scs.index_pairs(6)
    prints = {t: {scs.level_fingerprint(g, t)
                  for g in (scs.gap_vector(b, pairs) for b in rulers)}
              for t in range(1, 18)}
    above = 0
    for mark_set in scs.all_marks(6, 17):
        value = scs.m_star_by_fingerprint(scs.gap_vector(mark_set, pairs), prints, 17)
        if value is not None and value > 3:
            above += 1
    in_verdict = "bounded by the ruler-to-ruler levels, here 3" in oi_receipt
    print(f"    non-rulers at (6,17) with m* > 3: {above}")
    print(f"    the committed receipt still prints the bound: {in_verdict}")
    c2 = above == 24 and in_verdict
    found += c2
    print(f"    DEFECT PRESENT: {c2}")

    # ------------------------------------------------------------------ C3
    print("\nC3  the erratum says the verdict was right")
    says_right = "the receipt and the verdict were right" in oi_erratum
    print(f"    ERRATUM.md contains that assurance: {says_right}")
    print(f"    while receipt.out still has the false bound: "
          f"{'bounded by the ruler-to-ruler levels, here 3' in oi_receipt}")
    c3 = says_right and "bounded by the ruler-to-ruler levels, here 3" in oi_receipt
    found += c3
    print(f"    DEFECT PRESENT: {c3}")

    # ------------------------------------------------------------------ C4
    print("\nC4  the title claims a mark-count universal that the ranges do not cover")
    title = scs_readme.splitlines()[0]
    ceiling = "for every span from that order's optimal diameter up to 60" in scs_readme
    print(f"    title: {title}")
    print(f"    the claim paragraph qualifies itself to span 60: {ceiling}")
    c4 = "No split class below seven marks" in title and ceiling
    found += c4
    print(f"    DEFECT PRESENT: {c4}")

    # ------------------------------------------------------------------ C5
    print("\nC5  the negative control gives a reason that is impossible")
    one, two = (0, 1, 4, 10, 12, 17), (0, 1, 4, 10, 15, 17)
    ga = scs.gap_vector(one, scs.index_pairs(6))
    gb = scs.gap_vector(two, scs.index_pairs(6))
    m3a = sum(1 for x in ga if x == 3)
    m3b = sum(1 for x in gb if x == 3)
    claimed = "one carries the difference 3 three times" in scs_readme
    print(f"    multiplicity of 3 in each ruler: {m3a} and {m3b}")
    print(f"    both are genuine rulers: {scs.is_ruler(ga)} {scs.is_ruler(gb)}")
    print(f"    the README still gives that reason: {claimed}")
    c5 = m3a == 1 and m3b == 1 and claimed
    found += c5
    print(f"    DEFECT PRESENT: {c5}")

    # ------------------------------------------------------------------ C6
    print("\nC6  an empty ruler pool is called undefined, not 1")
    six_atoms = list(scs.all_marks(4, 5))
    values = {m: scs.m_star_by_definition(m, [], 5) for m in six_atoms}
    says_undefined = "undefined" in scs_script and "undefined" in scs_receipt
    print(f"    at (4,5) there are no rulers; the values are {sorted(set(values.values()))}")
    print(f"    script and receipt both say undefined: {says_undefined} "
          f"(README now says it differently)")
    c6 = set(values.values()) == {1} and says_undefined
    found += c6
    print(f"    DEFECT PRESENT: {c6}")

    # ------------------------------------------------------------------ C7
    print("\nC7  the documented replay captures stderr, so it cannot diff clean")
    captures = "2>&1" in scs_readme
    to_stderr = "file=sys.stderr" in scs_script
    in_receipt = "elapsed" in scs_receipt
    print(f"    README redirects stderr into the compared file: {captures}")
    print(f"    the script prints elapsed to stderr: {to_stderr}")
    print(f"    the committed receipt contains an elapsed line: {in_receipt}")
    c7 = captures and to_stderr and not in_receipt
    found += c7
    print(f"    DEFECT PRESENT: {c7}")

    # ------------------------------------------------------------------ C8
    print("\nC8  a sentence says no sweep number changed, and two did")
    says_unchanged = "No number in the sweep" in scs_readme
    four_span = "34,210" in scs_readme
    total_now = "7,469,172" in scs_readme
    print(f"    README says no sweep number changed: {says_unchanged}")
    print(f"    while it also states 34,210 at four marks: {four_span}")
    print(f"    and 7,469,172 sets in all: {total_now}")
    c8 = says_unchanged and four_span and total_now
    found += c8
    print(f"    DEFECT PRESENT: {c8}")

    # ------------------------------------------------------------------ C9
    print("\nC9  the fixed-N hypergraph claim is asserted while its own file disclaims it")
    asserted = "function of the fixed-`N` hypergraph" in oi_readme
    disclosed = "the refutation resting on it is not reproduced" in oi_readme
    print(f"    README lists it among conditions that survive in general: {asserted}")
    print(f"    and elsewhere says the refutation is not reproduced: {disclosed}")
    c9 = asserted and disclosed
    found += c9
    print(f"    DEFECT PRESENT: {c9}")

    # ------------------------------------------------------------------ mutation test
    print("\nC1 mutation test (appended qualifiers must clear the unqualified sentence)")
    # The carrier is synthetic so the test measures the detector, not whether
    # the current README still has the sentence (a C1 repair should fail on
    # the defect count, not by skipping this check).
    carrier = "header\n" + UNQUALIFIED_C1 + "\nfooter"
    mutation_ok = carries_unqualified_c1(carrier)
    if not mutation_ok:
        print("    the unqualified sentence itself is not recognised")
    for qualifier in C1_QUALIFIERS:
        mutated = carrier.replace(
            UNQUALIFIED_C1,
            "The identity is proved in general" + qualifier + ";",
            1,
        )
        still_matches = carries_unqualified_c1(mutated)
        status = "cleared" if not still_matches else "STILL MATCHES"
        print(f"    qualifier {qualifier!r}: {status}")
        if still_matches:
            mutation_ok = False
    print(f"    qualifier mutations rejected: {mutation_ok}")

    # ------------------------------------------------------------------ verdict
    print("\n" + "=" * 78)
    ok = found == total and mutation_ok
    print(f"defects confirmed present in the merged files: {found} of {total}")
    print("RESULT: PASS" if ok else "RESULT: FAIL")
    print("This script asserts the defects are still there, and that an in-place")
    print("qualification of the C1 sentence is not accepted as the cited claim.")
    # Sentinel: a clean run passes this line. A crash after RESULT: FAIL
    # cannot reach it, or will also leave a traceback.
    print("CHECK COMPLETE")
    # Exit declaration: the last thing a clean run prints, and the last
    # stdout line. It carries the exit code this run will return, and
    # repair_control_v2.py matches it against the real exit code. A fatal
    # exit after CHECK COMPLETE (SystemExit with a message, os._exit, a
    # signal) either never reaches this line or exits with another code.
    exit_code = 0 if ok else 1
    print(f"EXIT: {exit_code}", flush=True)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
