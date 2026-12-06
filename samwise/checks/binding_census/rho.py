# SCRIPT: SAMWISE_BINDING_RHO
# rho = W / W_req from the paper's Notation section, exact rationals, theta0 = 1/9.
import sys

from fractions import Fraction
from collections import defaultdict
MARGIN = Fraction(227529, 109744)   # recorded margin rho >= 2.0733 (k = 9 minimum)
def rho(A, u):
    N = A[-1] + 1; k = len(A); T = N + u - 1; ab = Fraction(k * u, T)
    W = sum((sum(a <= j - 1 for a in A) - ab) ** 2 + (sum(a >= N - j for a in A) - ab) ** 2 for j in range(1, u))
    return W / (Fraction(1, 9) * Fraction(u ** 3, T))
for f in sys.argv[1:]:
    rows = [list(map(int, l.split())) for l in open(f) if l.strip()]
    for r in rows:
        A = r[2:]; d = [b - a for i, a in enumerate(A) for b in A[i+1:]]
        assert len(set(d)) == len(d) and set(range(1, r[1])) <= set(d), r
    if not rows: print(f, 0); continue
    best = min(rows, key=lambda r: rho(r[2:], r[1]))
    rb = rho(best[2:], best[1])
    print(f"{f}: sets={len(rows)} spans {min(r[0] for r in rows)}-{max(r[0] for r in rows)} "
          f"min rho={rb} = {float(rb):.4f} at span {best[0]}; below the margin 227529/109744: "
          f"{sum(rho(r[2:], r[1]) < MARGIN for r in rows)}")
