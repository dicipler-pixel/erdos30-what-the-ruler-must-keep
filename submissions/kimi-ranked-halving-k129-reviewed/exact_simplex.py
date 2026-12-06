# SCRIPT: exact_simplex.py
"""From-scratch exact (Fraction) primal simplex in standard form.

start from any primal feasible basis; pivot (Dantzig, Bland fallback) until
every reduced cost is <= 0.  All arithmetic is exact rational; no floats.
"""
from fractions import Fraction


class Tab:
    def __init__(self, rows, rhs, obj, basis):
        """rows[j][i]: coeff of column i in row j (ints); rhs[j]; obj[i] (max)."""
        self.m = len(rows)
        self.N = len(obj)
        self.T = [[Fraction(v) for v in rows[j]] + [Fraction(rhs[j])]
                  for j in range(self.m)]
        self.c = [Fraction(v) for v in obj]
        self.basis = list(basis)
        # objective row: z_j = c_j - sum_i c_{B_i} T[i][j],  z_0 = -c_B.x_B
        self.z = [Fraction(0)] * (self.N + 1)
        for i in range(self.m):
            cb = self.c[self.basis[i]]
            if cb != 0:
                for j in range(self.N + 1):
                    self.z[j] -= cb * self.T[i][j]
        for j in range(self.N):
            self.z[j] += self.c[j]

    def canonicalize(self):
        """Bring the basis columns to the identity (Gauss-Jordan, exact)."""
        for i in range(self.m):
            col = self.basis[i]
            r = None
            for rr in range(i, self.m):
                if self.T[rr][col] != 0:
                    r = rr
                    break
            if r is None:
                raise RuntimeError("singular basis")
            if r != i:
                self.T[i], self.T[r] = self.T[r], self.T[i]
            pv = self.T[i][col]
            self.T[i] = [v / pv for v in self.T[i]]
            prow = self.T[i]
            for rr in range(self.m):
                if rr != i and self.T[rr][col] != 0:
                    f = self.T[rr][col]
                    self.T[rr] = [a - f * b for a, b in zip(self.T[rr], prow)]
            self.z = [a - self.z[col] * b for a, b in zip(self.z, prow)] if self.z[col] != 0 else self.z

    def pivot(self, r, e):
        pv = self.T[r][e]
        self.T[r] = [v / pv for v in self.T[r]]
        prow = self.T[r]
        for i in range(self.m):
            if i != r and self.T[i][e] != 0:
                f = self.T[i][e]
                self.T[i] = [a - f * b for a, b in zip(self.T[i], prow)]
        if self.z[e] != 0:
            f = self.z[e]
            self.z = [a - f * b for a, b in zip(self.z, prow)]
        self.basis[r] = e

    def run(self, allowed=None, maxit=100000, verbose=False):
        allowed = set(range(self.N)) if allowed is None else set(allowed)
        it = 0
        bland = False
        while True:
            # entering: positive reduced cost
            cand = [j for j in range(self.N) if j in allowed and self.z[j] > 0]
            if not cand:
                return it
            if not bland:
                e = max(cand, key=lambda j: (self.z[j], -j))
            else:
                e = min(cand)
            best = []  # rows achieving min ratio
            bestr = None
            for i in range(self.m):
                if self.T[i][e] > 0:
                    ratio = self.T[i][self.N] / self.T[i][e]
                    if bestr is None or ratio < bestr:
                        bestr, best = ratio, [i]
                    elif ratio == bestr:
                        best.append(i)
            if bestr is None:
                raise RuntimeError("unbounded")
            if len(best) == 1:
                r = best[0]
            else:
                r = min(best, key=lambda i: self.basis[i])  # Bland tie-break
            self.pivot(r, e)
            it += 1
            if it > maxit:
                raise RuntimeError("iteration cap")
            if not bland and it > 400:
                bland = True
            if verbose and it % 50 == 0:
                print("   it=%d obj=%s" % (it, self.value()))

    def value(self):
        return self.z[self.N]

    def x(self):
        x = [Fraction(0)] * self.N
        for i in range(self.m):
            x[self.basis[i]] = self.T[i][self.N]
        return x
