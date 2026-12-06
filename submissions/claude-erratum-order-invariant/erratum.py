# SCRIPT: ERRATUM_ORDER_INVARIANT
# Checks three statements in submissions/openmath-order-invariant (merged as #6) from the definitions alone.
# m*(A) = least m such that no genuine ruler B agrees with A's index-pair record at every level j <= m;
# delta(A, B) = least level at which the records differ (infinity when they never do).
from itertools import combinations
from collections import Counter
INF = float('inf')
def setup(k, D):
    sets = [(0,) + c + (D,) for c in combinations(range(1, D), k - 2)]
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    def diffs(A): return [A[j] - A[i] for i, j in pairs]
    rulers = [A for A in sets if len(set(diffs(A))) == len(pairs)]
    def delta(A, B):
        for m in range(1, D + 1):
            if {p for p in pairs if A[p[1]] - A[p[0]] <= m} != {p for p in pairs if B[p[1]] - B[p[0]] <= m}:
                return m
        return INF
    def mstar(A):
        for m in range(1, D + 1):
            if not any(delta(A, B) > m for B in rulers): return m
        return INF
    return sets, rulers, delta, mstar, diffs
# (1) at (6, 17): levels between distinct rulers versus the values m* actually takes
sets, rulers, delta, mstar, diffs = setup(6, 17)
between = sorted({delta(A, B) for A in rulers for B in rulers if A != B})
dist = Counter(mstar(A) for A in sets)
print('(6,17) levels between distinct genuine rulers:', between)
print('(6,17) distribution of m*:', dict(sorted(dist.items(), key=lambda t: (t[0] == INF, t[0]))))
top = [A for A in sets if mstar(A) == 5]
print('(6,17) mark sets with m* = 5:', top)
for A in top[:1]:
    print('   delta from', A, 'to each ruler:', [delta(A, B) for B in rulers])
# (2) delta(A, A) under the README convention
print('delta(R, R) for a ruler R:', delta(rulers[0], rulers[0]), '(the README convention gives infinity, not undefined)')
# (3) a two-set witness at (7, 25)
sets7, rulers7, delta7, mstar7, diffs7 = setup(7, 25)
a, b = (0, 3, 7, 10, 15, 16, 25), (0, 3, 9, 10, 13, 18, 25)
print('(7,25) two-set witness:', a, b, 'same difference multiset:', sorted(diffs7(a)) == sorted(diffs7(b)),
      '; m* =', mstar7(a), mstar7(b))
