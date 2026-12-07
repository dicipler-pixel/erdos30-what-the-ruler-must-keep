# SCRIPT: SPLIT_CLASS_SPAN_01
#
# Which difference-multiset class is the first one split by m*?
#
# Continues submissions/openmath-order-invariant. Two mark sets are homometric when
# they share a difference multiset. m* is finite on non-rulers and infinite on genuine
# rulers, so a class splits exactly when two of its members are non-rulers with
# different m*. This script searches every endpoint-fixed mark set in a declared range
# and reports every split class it finds.
#
# Run:  python3 split_classes.py
# Output committed beside this file as receipt.out.

from itertools import combinations
from collections import defaultdict
import sys
import time

PAIRS_CACHE = {}


def index_pairs(k):
    if k not in PAIRS_CACHE:
        PAIRS_CACHE[k] = [(i, j) for i in range(k) for j in range(i + 1, k)]
    return PAIRS_CACHE[k]


def gap_vector(marks, pairs):
    return tuple(marks[j] - marks[i] for i, j in pairs)


def all_marks(k, D):
    for middle in combinations(range(1, D), k - 2):
        yield (0,) + middle + (D,)


def is_ruler(gaps):
    return len(set(gaps)) == len(gaps)


def level_fingerprint(gaps, t):
    """Gap of each index pair, with 0 standing for 'longer than t'."""
    return tuple(x if x <= t else 0 for x in gaps)


def first_difference_level(A, B):
    """Least level at which the record sets differ, from the gap vectors.

    The records agree through level t exactly when no index pair has
    min(gap_A, gap_B) <= t with gap_A != gap_B, so the least level at which they
    differ is the smallest min(gap_A, gap_B) over the pairs whose gaps differ.
    """
    best = None
    for x, y in zip(A, B):
        if x != y:
            low = x if x < y else y
            if best is None or low < best:
                best = low
    return best


def record(marks, m):
    return tuple((i, j) for i in range(len(marks))
                 for j in range(i + 1, len(marks)) if marks[j] - marks[i] <= m)


def first_difference_level_by_definition(A_marks, B_marks, D):
    """The same quantity straight from the definition, for cross-checking."""
    for m in range(1, D + 1):
        if record(A_marks, m) != record(B_marks, m):
            return m
    return None


def m_star_by_definition(marks, ruler_marks, D):
    """m* straight from the record sets, independent of the fingerprint method."""
    for m in range(1, D + 1):
        if not any(all(record(marks, j) == record(B, j) for j in range(1, m + 1))
                   for B in ruler_marks):
            return m
    return None


def m_star_by_fingerprint(gaps, ruler_fingerprints, cap):
    """Least level at which no genuine ruler matches; None means no level (a ruler)."""
    for t in range(1, cap + 1):
        if level_fingerprint(gaps, t) not in ruler_fingerprints[t]:
            return t
    return None


def find_splits(k, D):
    """Return (splits, counts) for every endpoint-fixed k-mark set at diameter D."""
    pairs = index_pairs(k)
    gap_vectors = []
    marks_list = []
    for marks in all_marks(k, D):
        marks_list.append(marks)
        gap_vectors.append(gap_vector(marks, pairs))

    ruler_flags = [is_ruler(g) for g in gap_vectors]
    ruler_gaps = [g for g, flag in zip(gap_vectors, ruler_flags) if flag]
    if not ruler_gaps:
        return None, {"atoms": len(gap_vectors), "rulers": 0}

    # Build ruler fingerprints only as far as they are needed.
    ruler_fingerprints = {}
    for t in range(1, D + 1):
        ruler_fingerprints[t] = {level_fingerprint(g, t) for g in ruler_gaps}

    classes = defaultdict(list)
    for i, g in enumerate(gap_vectors):
        classes[tuple(sorted(g))].append(i)
    many = [members for members in classes.values() if len(members) > 1]

    splits = []
    infinite = 0
    for members in many:
        starred = [(i, m_star_by_fingerprint(gap_vectors[i], ruler_fingerprints, D))
                   for i in members]
        if any(s is None for _, s in starred):
            infinite += len(members)
        values = {s for _, s in starred}
        if len(values) > 1:
            splits.append([(marks_list[i], s) for i, s in starred])

    # Count infinite m* over every set, not only the multi-member classes.
    all_infinite = sum(1 for g in gap_vectors
                       if m_star_by_fingerprint(g, ruler_fingerprints, D) is None)

    counts = {"atoms": len(gap_vectors), "rulers": len(ruler_gaps),
              "classes": len(classes), "many": len(many),
              "infinite": all_infinite,
              "ruler_marks": [marks_list[i] for i, flag in enumerate(ruler_flags) if flag]}
    return splits, counts


def main():
    started = time.time()
    print("SPLIT_CLASS_SPAN_01")
    print("=" * 78)

    # ------------------------------------------------------------------ (1)
    print("\n(1) the fast formula for the first differing level agrees with the"
          " definition")
    k, D = 6, 17
    pairs = index_pairs(k)
    marks_all = list(all_marks(k, D))
    gaps_all = [gap_vector(m, pairs) for m in marks_all]
    checked = mismatches = 0
    for i in range(len(marks_all)):
        for j in range(i + 1, len(marks_all)):
            by_formula = first_difference_level(gaps_all[i], gaps_all[j])
            by_definition = first_difference_level_by_definition(
                marks_all[i], marks_all[j], D)
            checked += 1
            if by_formula != by_definition:
                mismatches += 1
    print(f"    (6, 17): {checked:,} unordered pairs of mark sets, "
          f"{mismatches} disagreements")

    # ------------------------------------------------------------------ (2)
    print("\n(2) m* is infinite exactly on the genuine rulers")
    for kk, DD in ((6, 17), (7, 25)):
        splits, counts = find_splits(kk, DD)
        verdict = "EQUAL" if counts["infinite"] == counts["rulers"] else "DIFFER"
        print(f"    k={kk}, D={DD}: sets with no separating level {counts['infinite']},"
              f" genuine rulers {counts['rulers']}  -> {verdict}")

    # ------------------------------------------------------------------ (3)
    print("\n(3) positive control: the method must find the known (7, 25) split")
    splits, counts = find_splits(7, 25)
    print(f"    k=7, D=25: {counts['atoms']:,} sets, {counts['rulers']} rulers,"
          f" {counts['many']:,} classes with more than one set, "
          f"{len(splits)} split")
    for members in splits:
        for marks, star in members:
            print(f"        {'(' + ', '.join(str(x) for x in marks) + ')':<34} m* = {star}")
    positive_ok = (len(splits) == 1
                   and [s for _, s in splits[0]] == [2, 1, 1, 2])
    print(f"    positive control: {'PASS' if positive_ok else 'FAIL'}"
          f" (expected exactly one split with values 2, 1, 1, 2)")

    # ------------------------------------------------------------------ (4)
    print("\n(4) the sweep. Only spans at or above the optimal diameter can split,")
    print("    because below it there is no genuine ruler and m* is undefined.")
    ranges = [(2, 1, 60), (3, 3, 60), (4, 6, 60), (5, 11, 60),
              (6, 17, 60), (7, 25, 35)]
    total_sets = 0
    found = []
    for kk, lo, hi in ranges:
        span_total = 0
        span_splits = 0
        first_split_D = None
        for DD in range(lo, hi + 1):
            sp, counts = find_splits(kk, DD)
            span_total += counts["atoms"]
            if sp:
                span_splits += len(sp)
                if first_split_D is None:
                    first_split_D = DD
                for members in sp:
                    found.append((kk, DD, members, counts["ruler_marks"]))
        total_sets += span_total
        note = (f"first split at D = {first_split_D}" if first_split_D
                else "no split")
        print(f"    k={kk}, D={lo}..{hi}: {span_total:,} sets, "
              f"{span_splits} split classes, {note}")
    print(f"    total sets searched: {total_sets:,}")

    # ------------------------------------------------------------------(4b)
    # The floor argument needs one fact outside the sweep: the least span that
    # carries a genuine ruler, order by order. Enumerating at a fixed diameter D
    # would not settle it -- a ruler of smaller diameter is not a set with
    # endpoints 0 and D. Each order below is settled by taking every mark set
    # inside {0, ..., opt-1} that starts at 0, whatever its maximum, and finding
    # no ruler; existence at opt is shown by an explicit optimal ruler.
    print("\n(4b) the least span carrying a genuine ruler, computed order by order")
    optimal = {4: 6, 5: 11, 6: 17, 7: 25, 8: 34}
    witness = {4: (0, 1, 4, 6), 5: (0, 1, 4, 9, 11), 6: (0, 1, 4, 10, 12, 17),
               7: (0, 1, 4, 10, 18, 23, 25), 8: (0, 1, 4, 9, 15, 22, 32, 34)}
    floor_ok = True
    for kk in sorted(optimal):
        opt = optimal[kk]
        limit = opt - 1
        kpairs = index_pairs(kk)
        below = 0
        below_rulers = 0
        for middle in combinations(range(1, limit + 1), kk - 1):
            marks = (0,) + middle
            below += 1
            if is_ruler(gap_vector(marks, kpairs)):
                below_rulers += 1
        w = witness[kk]
        exists = (len(w) == kk and w[0] == 0 and w[-1] == opt
                  and is_ruler(gap_vector(w, kpairs)))
        if below_rulers or not exists:
            floor_ok = False
        print(f"    k={kk}: {below:,} sets inside {{0, ..., {limit}}} that start at 0, "
              f"{below_rulers} genuine rulers; at span {opt} the ruler "
              f"{'(' + ', '.join(str(x) for x in w) + ')'} exists")
    print(f"    so the least span is 6, 11, 17, 25, 34 at four to eight marks, computed"
          f" here{' ' if floor_ok else ' -- MISMATCH '}(not cited)")
    print("    a set with more marks contains an eight-mark subset, and a subset of a")
    print("    genuine ruler is one, so no mark set of eight or more has a ruler below 34")

    # ------------------------------------------------------------------ (5)
    print("\n(5) every split class found, with its raw marks")
    if not found:
        print("    none")
    rederived = 0
    for kk, DD, members, ruler_marks in found:
        print(f"    k={kk}, D={DD}")
        for marks, star in members:
            again = m_star_by_definition(marks, ruler_marks, DD)
            agree = "same" if again == star else "DIFFERS"
            if again == star:
                rederived += 1
            print(f"        {'(' + ', '.join(str(x) for x in marks) + ')':<34}"
                  f" m* = {star:<5} by the definition: {again!s:<5} ({agree})")
    print(f"    re-derived by the definition from the record sets: {rederived} of "
          f"{sum(len(m) for _, _, m, _ in found)}")

    # ------------------------------------------------------------------ (6)
    print("\n(6) negative controls")
    passed = total = 0

    # A planted claim that a class at (6, 40) splits. There is no split there.
    total += 1
    sp40, _ = find_splits(6, 40)
    claim = bool(sp40)
    print(f"    'a class splits at k=6, D=40': "
          f"{'ACCEPTED - WRONG' if claim else 'rejected'}")
    if not claim:
        passed += 1

    # A planted pair claimed to be homometric. They are not: one holds a 3, the other not.
    total += 1
    A, B = (0, 1, 4, 10, 12, 17), (0, 1, 4, 10, 15, 17)
    same = sorted(gap_vector(A, index_pairs(6))) == sorted(gap_vector(B, index_pairs(6)))
    print(f"    'the two rulers {A} and {B} are homometric': "
          f"{'ACCEPTED - WRONG' if same else 'rejected'}")
    if not same:
        passed += 1

    # A planted claim that a non-ruler has no separating level.
    total += 1
    _, counts = find_splits(6, 25)
    target = None
    for marks in all_marks(6, 25):
        g = gap_vector(marks, index_pairs(6))
        if not is_ruler(g):
            target = marks
            break
    claim = counts["infinite"] == counts["atoms"]
    print(f"    'no level separates any set at k=6, D=25': "
          f"{'ACCEPTED - WRONG' if claim else 'rejected'}"
          f" ({counts['infinite']} of {counts['atoms']:,} have no separating level)")
    if not claim:
        passed += 1

    print(f"    controls passed: {passed} of {total}")

    # ------------------------------------------------------------------ verdict
    spans_of_splits = sorted({DD for _, DD, _, _ in found})
    marks_of_splits = sorted({kk for kk, _, _, _ in found})
    first_span = spans_of_splits[0] if spans_of_splits else None
    every_member_rederived = rederived == sum(len(m) for _, _, m, _ in found)
    ok = (mismatches == 0 and positive_ok and passed == total
          and every_member_rederived
          and floor_ok
          and marks_of_splits in ([], [7])
          and first_span == 25)
    print("\n" + "=" * 78)
    print("RESULT: PASS" if ok else "RESULT: FAIL")
    print(f"elapsed {time.time() - started:.1f} s", file=sys.stderr)
    print()
    print("What the sweep establishes, at the grade of the ranges printed above:")
    small = sum(1 for kk, _, _, _ in found if kk <= 6)
    print("  - no difference-multiset class splits at k = 2, 3, 4, 5 or 6, for any")
    print("    span from that order's optimal diameter up to 60; split classes")
    print(f"    reported there: {small}")
    print(f"  - split classes first appear at k = 7, span {first_span}; the searched")
    print(f"    range holds {len(found)} of them, at spans {spans_of_splits}")
    print("  - span 25 is the smallest span at which a split can exist at all, and")
    print("    section (4b) computes every leg of that: the least span carrying a")
    print("    genuine ruler is 6, 11, 17, 25, 34 at four to eight marks, and a set")
    print("    with more marks contains an eight-mark subset, so nothing of nine or")
    print("    more has a ruler below 34 either")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
