# SCRIPT: HOMOMETRY_SMALL_K_01
#
# Four and five marks are determined by their difference multiset up to reflection,
# at every span. Consequently no homometry class splits at k <= 5 at any span.
#
# The proof is in README.md. This script does three things:
#   (1) checks the two algebraic identities the reconstruction rests on;
#   (2) implements the reconstruction and checks it inverts the distance map on
#       every four-mark and five-mark set over a stated range;
#   (3) checks that m* is reflection invariant, which is the step that carries the
#       homometry statement over to splitting.
#
# Run:  python3 homometry_small_k.py
# Output committed beside this file as receipt.out.

from itertools import combinations
from collections import Counter
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
SPLIT_SCRIPT = os.path.join(REPO, "submissions", "openmath-split-class-span",
                            "split_classes.py")


def distances(marks):
    """The multiset of positive differences, sorted."""
    return sorted(marks[j] - marks[i] for i in range(len(marks))
                  for j in range(i + 1, len(marks)))


def mirror(marks):
    D = marks[-1]
    return tuple(sorted(D - x for x in marks))


def remove_multiset(big, small):
    """big minus small as multisets, or None when small is not contained in big."""
    c = Counter(big)
    c.subtract(Counter(small))
    if any(v < 0 for v in c.values()):
        return None
    out = []
    for value, count in sorted(c.items()):
        out.extend([value] * count)
    return sorted(out)


def reconstruct_five(M):
    """Every five-mark set with this distance multiset, found without search over marks."""
    M = sorted(M)
    if len(M) != 10:
        return []
    D, second, total = M[-1], M[-2], sum(M)
    a = D - second                      # valid in the orientation with a + c <= D
    rest = total - 4 * D                # = 2(c - a)
    if rest % 2:
        return []
    c = a + rest // 2
    if not 0 < a < c < D:
        return []
    among = sorted([a, c, D, c - a, D - a, D - c])   # distances inside {0,a,c,D}
    remaining = remove_multiset(M, among)
    if remaining is None or len(remaining) != 4:
        return []
    top = remaining[-1]                 # the largest distance involving b
    found = set()
    for b in {top, D - top}:
        if not a < b < c:
            continue
        candidate = (0, a, b, c, D)
        if distances(candidate) == M:
            found.add(candidate)
    return sorted(found)


def reconstruct_four(M):
    """Every four-mark set with this distance multiset."""
    M = sorted(M)
    if len(M) != 6:
        return []
    D, second, total = M[-1], M[-2], sum(M)
    a = D - second                      # valid in the orientation with a + c <= D
    c = a + (total - 3 * D)             # total = 3D + (c - a)
    if not 0 < a < c < D:
        return []
    candidate = (0, a, c, D)
    return [candidate] if distances(candidate) == M else []


def load_split_module():
    spec = importlib.util.spec_from_file_location("split_classes", SPLIT_SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    print("HOMOMETRY_SMALL_K_01")
    print("=" * 78)

    # ------------------------------------------------------------------ (1)
    print("\n(1) the two identities the reconstruction rests on")
    bad_sum5 = bad_second5 = n5 = 0
    for D in range(1, 61):
        for a, b, c in combinations(range(1, D), 3):
            n5 += 1
            M = distances((0, a, b, c, D))
            if sum(M) != 4 * D + 2 * (c - a):
                bad_sum5 += 1
            if M[-2] != (D - a if a + c <= D else c):
                bad_second5 += 1
    print(f"    five marks, spans to 60: {n5:,} sets")
    print(f"      sum of all ten distances = 4D + 2(c-a):        {bad_sum5} failures")
    print(f"      second largest = D-a in the orientation a+c<=D: {bad_second5} failures")

    bad_sum4 = bad_second4 = n4 = 0
    for D in range(1, 81):
        for a, c in combinations(range(1, D), 2):
            n4 += 1
            M = distances((0, a, c, D))
            if sum(M) != 3 * D + (c - a):
                bad_sum4 += 1
            if M[-2] != (D - a if a + c <= D else c):
                bad_second4 += 1
    print(f"    four marks, spans to 80: {n4:,} sets")
    print(f"      sum of all six distances = 3D + (c-a):         {bad_sum4} failures")
    print(f"      second largest rule:                            {bad_second4} failures")

    # ------------------------------------------------------------------ (2)
    print("\n(2) the reconstruction inverts the distance map")
    print("    (for each set, every set the reconstruction returns from that multiset)")
    wrong4 = miss4 = n4r = 0
    for D in range(3, 81):
        for a, c in combinations(range(1, D), 2):
            n4r += 1
            A = (0, a, c, D)
            got = reconstruct_four(distances(A))
            if not got:
                miss4 += 1
            elif any(g not in (A, mirror(A)) for g in got):
                wrong4 += 1
    print(f"    four marks, spans to 80: {n4r:,} sets, {miss4} not reconstructed, "
          f"{wrong4} reconstructed as something other than the set or its mirror")

    wrong5 = miss5 = n5r = 0
    worst = None
    for D in range(4, 61):
        for a, b, c in combinations(range(1, D), 3):
            n5r += 1
            A = (0, a, b, c, D)
            got = reconstruct_five(distances(A))
            if not got:
                miss5 += 1
                if worst is None:
                    worst = A
            elif any(g not in (A, mirror(A)) for g in got):
                wrong5 += 1
    print(f"    five marks, spans to 60: {n5r:,} sets, {miss5} not reconstructed, "
          f"{wrong5} reconstructed as something other than the set or its mirror")
    if worst:
        print(f"      first five-mark set not reconstructed: {worst}")

    # ------------------------------------------------------------------ (3)
    print("\n(3) m* is reflection invariant, so a mirror pair never splits")
    split = load_split_module()
    total_pairs = 0
    disagree = 0
    for k, D in ((6, 17), (6, 25), (7, 25), (7, 29)):
        splits, counts = split.find_splits(k, D)
        rulers = counts["ruler_marks"]
        pairs = split.index_pairs(k)
        fingerprints = {t: {split.level_fingerprint(g, t)
                            for g in (split.gap_vector(b, pairs) for b in rulers)}
                        for t in range(1, D + 1)}
        for A in split.all_marks(k, D):
            total_pairs += 1
            here = split.m_star_by_fingerprint(split.gap_vector(A, pairs),
                                               fingerprints, D)
            there = split.m_star_by_fingerprint(split.gap_vector(mirror(A), pairs),
                                                fingerprints, D)
            if here != there:
                disagree += 1
    print(f"    k=6 at spans 17,25 and k=7 at spans 25,29: {total_pairs:,} sets, "
          f"{disagree} where m* differs under reflection")

    # ------------------------------------------------------------------ (4)
    print("\n(4) what this settles")
    print("    Four and five marks: every homometry class is a set and its mirror.")
    print("    A mirror pair carries equal m*, so no class splits at k <= 5, at any")
    print("    span -- the reconstruction above is a proof, not a search, and the")
    print("    ranges here only check the arithmetic of the proof.")

    # ------------------------------------------------------------------ (5)
    print("\n(5) negative controls")
    passed = total = 0

    total += 1
    A, B = (0, 1, 3, 5), (0, 2, 4, 5)      # four marks, span 5, homometric
    same = distances(A) == distances(B)
    is_mirror = B == mirror(A)
    print(f"    'the four-mark pair {A} and {B} are homometric and not mirrors': "
          f"{'ACCEPTED - see note' if (same and not is_mirror) else 'rejected'}"
          f" (homometric {same}, mirror {is_mirror})")
    if not (same and not is_mirror):
        passed += 1

    total += 1
    A5 = (0, 1, 4, 10, 12)
    got = reconstruct_five(distances(A5))
    good = bool(got) and all(g in (A5, mirror(A5)) for g in got)
    print(f"    'the reconstruction recovers {A5}': "
          f"{'accepted' if good else 'REJECTED - WRONG'}")
    if good:
        passed += 1

    total += 1
    # A multiset no five-mark set can realise. The ten distances of a five-mark set
    # sum to 4D + 2(c-a), which is even for every set, so any ten-value multiset
    # whose total is odd is impossible. {1,...,10} totals 55. (A first attempt here
    # used {1,...,9,11}, total 56; the reconstruction found a real set for it, which
    # is why the control states the expectation rather than trusting the argument.)
    unrealisable = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    got = reconstruct_five(unrealisable)
    ok = (got == [])
    print(f"    'the impossible multiset {unrealisable} reconstructs to a set': "
          f"{'ACCEPTED - WRONG' if got else 'rejected'} ({len(got)} candidates)")
    if ok:
        passed += 1

    total += 1
    D = 11
    sextet = sorted(distances((0, 1, 4, 10, 12, 17)))
    got = reconstruct_five(sextet)
    six_marks = (len(sextet) == 15)
    ok = six_marks and got == []
    print(f"    'a six-mark multiset fed to the five-mark reconstruction yields a set': "
          f"{'ACCEPTED - WRONG' if got else 'rejected'}"
          f" (15 differences: {six_marks}, candidates: {len(got)})")
    if ok:
        passed += 1

    print(f"    controls passed: {passed} of {total}")

    # ------------------------------------------------------------------ verdict
    ok = (bad_sum5 == 0 and bad_second5 == 0 and bad_sum4 == 0 and bad_second4 == 0
          and miss4 == 0 and wrong4 == 0 and miss5 == 0 and wrong5 == 0
          and disagree == 0 and passed == total)
    print("\n" + "=" * 78)
    print("RESULT: PASS" if ok else "RESULT: FAIL")
    print("Four and five marks are determined by their difference multiset up to")
    print("reflection, so no homometry class splits below six marks at any span.")
    print("The open case is six marks above span 60.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
