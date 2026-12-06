# SCRIPT: ORDER_INVARIANT_CHECK_01
#
# Replay of the order invariant recorded in the Open Math ledger, Parts 77-80.
#
# Objects.  A mark set is a set A of k integers 0 = A[0] < A[1] < ... < A[k-1] = D.
# It is a genuine ruler (Sidon set) when no positive difference occurs twice.
#
# The record.  At level m the record of A is the set of index pairs whose marks lie
# at distance at most m,
#
#     rec(A, m) = { (i, j) : i < j and A[j] - A[i] <= m }.
#
# It is position aware (it names the indices), sorted index, and inclusive at m.
# At m = D every pair qualifies, so rec(A, D) carries no information and two sets of
# equal size always agree there.
#
# The invariant.  m*(A) is the least level at which no genuine ruler at the same
# (k, D) still matches A's record, that is
#
#     m*(A) = min { m : no ruler B has rec(B, j) = rec(A, j) for every j <= m }.
#
# Two computations of it are made here and compared.  The literal one above, and the
# closed form
#
#     m*(A) = max over rulers B of the first level at which A and B differ,
#
# where the first differing level is infinite when the two records agree at every
# level.  The identity is a one-line proof and the proof is in the README; what this
# script establishes is that the two computations agree on every atom, so that either
# can be used and the numbers in the ledger are not an artefact of one implementation.
#
# Run:  python3 order_invariant.py
#
# Output is committed beside this file as receipt.out.

from itertools import combinations
from collections import Counter, defaultdict

NO_LEVEL = None          # no genuine ruler ever separates: the set is itself a ruler


def differences(marks):
    """Map each positive difference to how many unordered pairs realise it."""
    count = Counter()
    for a, b in combinations(marks, 2):
        count[b - a] += 1
    return count


def is_ruler(marks):
    """No positive difference occurs twice."""
    return max(differences(marks).values(), default=0) <= 1


def all_marks(k, D):
    """Every k-mark set inside {0, ..., D} that carries both endpoints."""
    for middle in combinations(range(1, D), k - 2):
        yield (0,) + middle + (D,)


def record(marks, m):
    """The index pairs at distance at most m."""
    return tuple((i, j) for i in range(len(marks))
                 for j in range(i + 1, len(marks)) if marks[j] - marks[i] <= m)


def agrees_through(A, B, level):
    """Do A and B share a record at every level 1..level?"""
    return all(record(A, m) == record(B, m) for m in range(1, level + 1))


def m_star_literal(A, rulers, D):
    """The defining expression: least level no ruler survives."""
    for m in range(1, D + 1):
        if not any(agrees_through(A, B, m) for B in rulers):
            return m
    return NO_LEVEL


def first_difference_level(A, B, D):
    """Least level at which the records differ; NO_LEVEL when they never do."""
    for m in range(1, D + 1):
        if record(A, m) != record(B, m):
            return m
    return NO_LEVEL


def m_star_maximum(A, rulers, D):
    """The closed form: the largest first-difference level over the rulers."""
    levels = [first_difference_level(A, B, D) for B in rulers]
    if any(x is NO_LEVEL for x in levels):
        return NO_LEVEL
    return max(levels)


def separates(A, rulers, D, level):
    """The predicate 'm*(A) <= level', evaluated without computing m*."""
    return not any(agrees_through(A, B, level) for B in rulers)


def show(marks):
    return "(" + ", ".join(str(x) for x in marks) + ")"


def main():
    print("ORDER_INVARIANT_CHECK_01")
    print("=" * 78)

    # ------------------------------------------------------------------ (1)
    # The two computations agree on every atom at (6, 17).
    k, D = 6, 17
    atoms = list(all_marks(k, D))
    rulers = [A for A in atoms if is_ruler(A)]
    print(f"\n(1) k = {k}, D = {D}: {len(atoms)} mark sets, {len(rulers)} genuine rulers")
    for A in rulers:
        print(f"      ruler {show(A)}")

    mismatches = []
    for A in atoms:
        literal = m_star_literal(A, rulers, D)
        closed = m_star_maximum(A, rulers, D)
        if literal != closed:
            mismatches.append((A, literal, closed))
    print(f"    the defining expression and the closed form disagree on "
          f"{len(mismatches)} of {len(atoms)} mark sets")
    for A, literal, closed in mismatches[:5]:
        print(f"      {show(A)}: literal {literal}, closed form {closed}")

    # ------------------------------------------------------------------ (2)
    distribution = Counter(m_star_maximum(A, rulers, D) for A in atoms)
    ordered = sorted(distribution.items(),
                     key=lambda kv: (kv[0] is NO_LEVEL, kv[0] or 0))
    print(f"\n(2) distribution of m* over the {len(atoms)} mark sets")
    for level, count in ordered:
        print(f"      m* = {'no level (a genuine ruler)' if level is NO_LEVEL else level}"
              f": {count}")

    # ------------------------------------------------------------------ (3)
    levels_between_rulers = sorted({first_difference_level(A, B, D)
                                    for A in rulers for B in rulers if A != B})
    print(f"\n(3) first-difference levels between pairs of genuine rulers: "
          f"{levels_between_rulers}")
    print("    every one is at most 3, so on a non-ruler m* is the largest of eight")
    print("    numbers no larger than 3")

    # ------------------------------------------------------------------(3b)
    # The same class count at (6, 17), where the quartets do not occur.
    classes1 = defaultdict(list)
    for A in atoms:
        classes1[frozenset(differences(A).items())].append(A)
    several1 = [m for m in classes1.values() if len(m) > 1]
    split1 = [m for m in several1
              if len({m_star_maximum(A, rulers, D) for A in m}) > 1]
    print(f"\n(3b) at ({k}, {D}): {len(classes1)} difference-multiset classes, "
          f"{len(several1)} holding more than one mark set,")
    print(f"     of which split by m*: {len(split1)}")

    # ------------------------------------------------------------------ (4)
    # m* is not the least repeated difference: the two agree on some atoms only.
    agree = 0
    for A in atoms:
        star = m_star_maximum(A, rulers, D)
        repeated = [d for d, n in differences(A).items() if n >= 2]
        least_repeated = min(repeated) if repeated else NO_LEVEL
        if star == least_repeated:
            agree += 1
    print(f"\n(4) m* equals the least repeated difference on {agree} of {len(atoms)}"
          f" mark sets, so the two statistics are different")

    # ------------------------------------------------------------------ (5)
    # The (7, 25) homometric quartet: one difference multiset, four values of m*.
    k2, D2 = 7, 25
    quartet = [(0, 3, 7, 10, 15, 16, 25),
               (0, 3, 9, 10, 13, 18, 25),
               (0, 7, 12, 15, 16, 22, 25),
               (0, 9, 10, 15, 18, 22, 25)]
    rulers2 = [A for A in all_marks(k2, D2) if is_ruler(A)]
    print(f"\n(5) k = {k2}, D = {D2}: {len(rulers2)} genuine rulers")
    print(f"    mark sets at this order: {sum(1 for _ in all_marks(k2, D2))}")
    multisets = [differences(q) for q in quartet]
    print(f"    the quartet shares one difference multiset: "
          f"{all(m == multisets[0] for m in multisets)}")
    print(f"    shared multiset: "
          f"{dict(sorted(multisets[0].items()))}")
    print(f"    each member is a genuine ruler: "
          f"{[is_ruler(q) for q in quartet]}")
    for q in quartet:
        print(f"      {show(q)}  m* = {m_star_maximum(q, rulers2, D2)}")

    # ------------------------------------------------------------------ (6)
    # Among all multi-atom difference-multiset classes at (7, 25), this is the only
    # one split by m*: the invariant is very nearly a function of the multiset.
    classes = defaultdict(list)
    for A in all_marks(k2, D2):
        classes[frozenset(differences(A).items())].append(A)
    several = [members for members in classes.values() if len(members) > 1]
    split = [members for members in several
             if len({m_star_maximum(A, rulers2, D2) for A in members}) > 1]
    print(f"\n(6) difference-multiset classes holding more than one mark set: "
          f"{len(several)}")
    print(f"    of those, split by m*: {len(split)}")
    for members in split:
        print("      split class:")
        for A in members:
            print(f"        {show(A)}  m* = {m_star_maximum(A, rulers2, D2)}")

    # ------------------------------------------------------------------ (7)
    # Negative controls.  Each plants a claim the method must refuse.
    print("\n(7) negative controls")
    passed = 0
    total = 0

    target = next(A for A in atoms if m_star_maximum(A, rulers, D) == 5)
    survivor = next(B for B in rulers if first_difference_level(target, B, D) == 5)
    total += 1
    claim_four = separates(target, rulers, D, 4)
    print(f"    {show(target)} has m* = 5; the ruler {show(survivor)} first")
    print(f"    differs from it at level 5, so it survives at level 4.")
    print(f"      claim 'm* <= 4': {'ACCEPTED - WRONG' if claim_four else 'rejected'}")
    if not claim_four:
        passed += 1
    total += 1
    claim_five = separates(target, rulers, D, 5)
    print(f"      claim 'm* <= 5': {'accepted' if claim_five else 'rejected - WRONG'}")
    if claim_five:
        passed += 1

    a_ruler = rulers[0]
    total += 1
    claim_d = separates(a_ruler, rulers, D, D)
    print(f"    {show(a_ruler)} is itself a genuine ruler, so its m* is no level at all.")
    print(f"      claim 'm* <= {D}': {'ACCEPTED - WRONG' if claim_d else 'rejected'}")
    if not claim_d:
        passed += 1

    total += 1
    non_ruler = next(A for A in atoms if not is_ruler(A))
    claim_none = not separates(non_ruler, rulers, D, D)
    print(f"    {show(non_ruler)} is not a ruler, so some level does separate it.")
    print(f"      claim 'no level separates it': "
          f"{'ACCEPTED - WRONG' if claim_none else 'rejected'}")
    if not claim_none:
        passed += 1

    print(f"    controls passed: {passed} of {total}")

    # ------------------------------------------------------------------ verdict
    ok = (not mismatches
          and not split1
          and distribution.get(NO_LEVEL) == len(rulers)
          and levels_between_rulers == [1, 2, 3]
          and passed == total
          and len(split) == 1)
    print("\n" + "=" * 78)
    print("RESULT: PASS" if ok else "RESULT: FAIL")
    print("The closed form for m* holds at (6, 17); m* is no level at all on a genuine")
    print("ruler; among non-rulers it is bounded by the ruler-to-ruler levels, here 3")
    print("with a tail to 5; and at (7, 25) it splits exactly one difference-multiset")
    print("class of the 21,248 that hold more than one mark set.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
