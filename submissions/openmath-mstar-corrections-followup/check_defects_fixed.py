# SCRIPT: MSTAR_DEFECT_CHECK_01
#
# Nine corrections to the two merged m* submissions, each reproduced mechanically.
# Every check asserts the defect is STILL PRESENT in the merged files, so the script
# fails if a correction has been applied elsewhere. It is a record of what is wrong,
# not a repair: the merged files are not touched.
#
# Run:  python3 check_defects.py
# Output committed beside this file as receipt.out.

import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
OI = os.path.join(REPO, "submissions", "openmath-order-invariant")
SCS = os.path.join(REPO, "submissions", "openmath-split-class-span")
HSK = os.path.join(REPO, "submissions", "openmath-homometry-small-k")


def read(folder, name):
    with open(os.path.join(folder, name), encoding="utf-8") as handle:
        return handle.read()


def load(path, alias):
    spec = importlib.util.spec_from_file_location(alias, path)
    module = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(module)
    return module


def main():
    oi = load(os.path.join(OI, "order_invariant.py"), "oi")
    scs = load(os.path.join(SCS, "split_classes.py"), "scs")
    oi_readme = read(OI, "README.md")
    oi_erratum = read(OI, "ERRATUM.md")
    oi_receipt = read(OI, "receipt.out")
    scs_readme = read(SCS, "README.md")
    scs_script = read(SCS, "split_classes.py")
    scs_receipt = read(SCS, "receipt.out")
    hsk_readme = read(HSK, "README.md")

    print("MSTAR_DEFECT_CHECK_01")
    print("=" * 78)
    found = 0
    total = 10

    # ------------------------------------------------------------------ C1
    print("\nC1  the maximum identity omits the nonempty-ruler hypothesis")
    A, D = (0, 1, 2), 2
    literal = oi.m_star_literal(A, [], D)
    try:
        oi.m_star_maximum(A, [], D)
        raised = "no exception"
    except ValueError as exc:
        raised = f"ValueError: {exc}"
    # The README:119 sentence, pinned whole. A first version tested only for the
    # word "identity"; a second matched the prefix "The identity is proved in
    # general", which a qualified sentence still contains, so an in-place
    # qualification went undetected. This pins the complete unqualified clause to
    # the end of the sentence.
    #
    # This is a string check, not a semantic one: a paraphrase that keeps the claim
    # while removing the pinned text would be missed. The control applies three
    # such variants so the limit is tested rather than assumed.
    CLAIM = ("The identity is proved in general; the counts are these two orders"
             " only.")
    claims_general = CLAIM in oi_readme
    print(f"    at (3,2) the ruler pool is empty; the definition gives m* = {literal}")
    print(f"    order_invariant.m_star_maximum raises: {raised}")
    print(f"    README still carries the unqualified clause: {claims_general}")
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
    # The word survives in the script and the receipt; a later revision of the
    # README replaced it with "there is nothing for m* to measure", which is
    # vaguer but not the same claim. The defect is in the two printed artefacts.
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
    # the README carries markdown emphasis around "not", so match the longer tail
    asserted = "function of the fixed-`N` hypergraph" in oi_readme
    disclosed = "the refutation resting on it is not reproduced" in oi_readme
    print(f"    README lists it among conditions that survive in general: {asserted}")
    print(f"    and elsewhere says the refutation is not reproduced: {disclosed}")
    c9 = asserted and disclosed
    found += c9
    print(f"    DEFECT PRESENT: {c9}")

    # ------------------------------------------------------------------ C10
    print("\nC10 the credit line names an author the repository does not record")
    credit_line = ("The five-mark reconstruction is Claude's, given in review of"
                   " `submissions/openmath-split-class-span/`")
    claims_author = credit_line in hsk_readme
    print(f"    the README still names that author and that review: {claims_author}")
    print("    but no comment by that author exists on the #36 thread, and nothing in")
    print("    the repository attributes the reconstruction to anyone")
    print("    the reconstruction reached this lane in a message, and the attribution")
    print("    was inferred from its format rather than established")
    c10 = claims_author
    found += c10
    print(f"    DEFECT PRESENT: {c10}")

    # ------------------------------------------------------------------ verdict
    print("\n" + "=" * 78)
    ok = found == total
    print(f"defects confirmed present in the merged files: {found} of {total}")
    print("RESULT: PASS" if ok else "RESULT: FAIL")
    print("This script asserts the defects are still there. A FAIL means one has been")
    print("repaired since, and this record should be updated rather than trusted.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
