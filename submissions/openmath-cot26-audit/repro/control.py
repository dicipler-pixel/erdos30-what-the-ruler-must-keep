# SCRIPT: control.py
"""Exact rational checks of the sign, independent of decimal square roots."""
from fractions import Fraction
for n, k, b in [(41, 10, Fraction("1.89")), (213269, 483, Fraction("1.88607"))]:
    # Both sides are positive before squaring. Wrong power k^(5/2) flips the sign.
    left = k*k - (n-1)
    if not (left > 0 and b*b*k**3 < left*left < b*b*k**5):
        raise ValueError(f"residual sign control failed for {k}")
    print(f"k={k} N={n} correct=positive old=negative")
