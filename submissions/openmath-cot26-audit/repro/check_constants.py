# SCRIPT: COT26_CONSTANTS_01
#!/usr/bin/env python3
"""Recompute the constants of Carter-O'Bryant-Tao, Corollaries 1.1 and 1.2.

Everything here follows from two numbers: the coefficient c in
    |A| <= N^{1/2} + c N^{1/4} + e
and the coefficient b = 2c in
    diam(A) >= k^2 - b k^{3/2}.
Run: python3 repro/check_constants.py
"""
from decimal import Decimal as D, getcontext, ROUND_CEILING
getcontext().prec = 50

def R(N, c, e):
    """the claimed cardinality bound at N"""
    return N.sqrt() + D(str(c)) * (N.sqrt()).sqrt() + D(str(e))

def constraint(k, N, b):
    """the diameter bound at k, against diam <= N-1"""
    return k * k - D(str(b)) * k * k.sqrt() - (N - 1)

def slack(k, c):
    """k^2(1/(1+c/sqrt k) - c/sqrt k) - 1 - (k^2 - 2c k^{3/2})"""
    s = k.sqrt()
    return D(str(c))**2 * k / (1 + D(str(c))/s) - 1

print("(1) the slack in Corollary 1.1 is exactly c^2 k/(1+c/sqrt k) - 1")

for k in [2, 3, 4, 10, 100, 10**4, 10**6, 10**9]:
    v = slack(D(k), 0.945)
    print("    k = %-10d slack = %s" % (k, str(v)[:22]))
value, arg = min((slack(D(k), 0.945), k) for k in range(2, 10**6 + 1))
print(f"    minimum over 2 <= k <= 10^6 is at k = {arg}:", str(value)[:20])

print()
print("(2) the demand: does k = R(N) satisfy the diameter constraint?")
print("    If it did, the substitution argument of the paper's line 484 would fail.")
for N, k, b, c, e in ((41, 10, 1.89, 0.945, 0.447),
                      (213269, 483, 1.88607, 0.94304, 0.44466)):
    r = R(D(N), c, e)
    holds = constraint(D(k), D(N), b)
    if holds <= 0:
        raise ValueError("integer test point must violate the diameter constraint")
    print("    Cor %s: N = %-7d R(N) = %s  k = %d  k^2 - b k^{3/2} - (N-1) = %s"
          % ("1.1" if k == 10 else "1.2", N, str(r)[:8], k, str(holds)[:8]))
    print("           k = R(N) would satisfy the constraint:",
          constraint(r, D(N), b) <= 0)

print()
print("(3) the additive constant the inversion actually gives")
for c, e in ((0.945, 0.447), (0.94304, 0.44466)):
    print("    c = %-8s stated e = %-8s  c^2/2 = %-10s  c^2 = %s"
          % (c, e, str(D(str(c))**2/2)[:10], str(D(str(c))**2)[:10]))

print()
print("(4) the internal inconsistency in the 'previous best' constant")
print("    the paper writes b_bar_inf <= 1.887 for Hou-Zhao's 0.9435, i.e. b = 2c;")
print("    by the same rule CHO25's 0.98183 gives b =", 2*0.98183, "not 1.98183")

print()
print("(5) I1 explicit bound, first admissible integer N and k - R(N)")
for kk, cc, ee in [(4, "0.945", "0.447"), (30, "0.945", "0.447"),
                   (50, "0.945", "0.447"), (483, "0.94304", "0.44466"),
                   (1000, "0.94304", "0.44466")]:
    k, c, e = D(kk), D(cc), D(ee)
    ratio = c / k.sqrt()
    threshold = k * k * (1 / (1 + ratio) - ratio)
    n = threshold.to_integral_value(rounding=ROUND_CEILING)
    gap = k - R(n, c, e)
    if not (n - 1 < threshold <= n and gap > 0):
        raise ValueError("expected a positive gap at the first admissible integer")
    print(f"    k={k} N={n} gap={gap:+.4f}")
