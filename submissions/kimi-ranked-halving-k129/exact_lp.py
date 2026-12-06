# SCRIPT: exact_lp.py
"""Exact rational LP optimum for the rank-relaxed halving inventory.

PRIMAL  P(k,M):
  max  sum_{u,s} score(u,s) x_{u,s}
  s.t. sum_s x_{u,s} <= 1                   for every odd root u <= M   [y_u  >= 0]
       sum_{u,s} card(u,s) x_{u,s} = k                                  [mu   free]
       sum_{u,s} cnt_j(u,s) x_{u,s} >= j     for j=1..J(M), T_j<=M      [nu_j >= 0]
       x >= 0
where card(u,s)=s, score(u,s)=u(2^s-1), cnt_j(u,s)=#{i<s: u 2^i <= T_j}.

DUAL (the certificate actually verified):
  min  sum_u lambda_u + k*mu - sum_j j*nu_j
  s.t. lambda_u >= score(u,s) - mu*s + sum_j nu_j cnt_j(u,s)   for all (u,s)
       lambda_u >= 0,  nu_j >= 0,  mu free

Weak duality gives, for every dual-feasible (lambda,mu,nu) and every primal
feasible x (hence every integer inventory):  sum score x <= sum lambda + k mu
- sum_j j nu_j.  Equality with a primal-feasible x proves the exact LP optimum.

FLOATS ARE ONLY USED TO GUESS A BASIS.  Every decisive number is recomputed in
Fraction arithmetic and asserted: primal feasibility, all reduced costs <= 0,
dual sign conditions, dual objective == primal objective.
"""
import json
import sys
from fractions import Fraction

from exact_simplex import Tab
from inventory import options


def build(k, M):
    T, opts = options(M)
    roots = sorted({o["u"] for o in opts})
    ridx = {u: i for i, u in enumerate(roots)}
    n = len(opts)
    mr, mc, mj = len(roots), 1, len(T)
    m = mr + mc + mj
    A = [[0] * n for _ in range(m)]
    b = [0] * m
    for i, o in enumerate(opts):
        A[ridx[o["u"]]][i] += 1
    for r in range(mr):
        b[r] = 1
    for i, o in enumerate(opts):
        A[mr][i] = o["card"]
    b[mr] = k
    for j in range(mj):
        for i, o in enumerate(opts):
            A[mr + mc + j][i] = -o["counts"][j]      # rank j: -sum cnt x <= -j
        b[mr + mc + j] = -(j + 1)
    c = [o["score"] for o in opts]
    slack_rows = [r for r in range(m) if r != mr]
    N = n + len(slack_rows)

    def col_coeff(r, j):
        if j < n:
            return A[r][j]
        return 1 if slack_rows[j - n] == r else 0

    return dict(k=k, M=M, T=T, opts=opts, roots=roots, ridx=ridx, A=A, b=b, c=c,
                n=n, m=m, mr=mr, mc=mc, mj=mj, N=N, slack_rows=slack_rows,
                col_coeff=col_coeff)


def float_guess(d):
    import numpy as np
    from scipy.optimize import linprog
    A = np.array(d["A"], float)
    b = np.array(d["b"], float)
    ub = [r for r in range(d["m"]) if r != d["mr"]]
    eq = [d["mr"]]
    res = linprog(np.array([-float(v) for v in d["c"]]), A_ub=A[ub], b_ub=b[ub],
                  A_eq=A[eq], b_eq=b[eq], bounds=[(0, None)] * d["n"], method="highs")
    assert res.status == 0, res.message
    return res.x


def gauss_solve(B, rhs):
    m = len(B)
    M = [row[:] + [rhs[i]] for i, row in enumerate(B)]
    for col in range(m):
        piv = next((r for r in range(col, m) if M[r][col] != 0), None)
        assert piv is not None, "singular"
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [v / pv for v in M[col]]
        for r in range(m):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[col])]
    return [M[i][m] for i in range(m)]


def starting_basis(d, xf, tol=1e-7):
    """Exact rank completion over Q, positive components first."""
    n, m = d["n"], d["m"]
    pos_x = [j for j in range(n) if xf[j] > tol]
    pos_s = []
    for t, r in enumerate(d["slack_rows"]):
        slack = d["b"][r] - sum(d["col_coeff"](r, i) * xf[i] for i in range(n))
        if slack > tol:
            pos_s.append(n + t)
    rest_x = [j for j in range(n) if j not in set(pos_x)]
    rest_s = [n + t for t in range(len(d["slack_rows"])) if (n + t) not in set(pos_s)]
    cols, echelon, used = [], [], set()
    for j in pos_x + pos_s + rest_x + rest_s:
        if j in used:
            continue
        v = [Fraction(d["col_coeff"](r, j)) for r in range(m)]
        for (pr, pv) in echelon:
            if v[pr] != 0:
                f = v[pr]
                v = [a - f * bb for a, bb in zip(v, pv)]
        piv = next((r for r in range(m) if v[r] != 0), None)
        if piv is None:
            continue
        echelon.append((piv, [a / v[piv] for a in v]))
        cols.append(j)
        used.add(j)
        if len(cols) == m:
            break
    assert len(cols) == m, (len(cols), m)
    return cols


def exact_verify(d, basis, x):
    """Independent exact verification of a claimed optimal basis + solution."""
    n, m, N = d["n"], d["m"], d["N"]
    assert all(v >= 0 for v in x), "primal infeasibility (x<0)"
    for r in range(m):
        lhs = sum(Fraction(d["col_coeff"](r, j)) * x[j] for j in range(N))
        assert lhs == d["b"][r], ("row violated", r, lhs, d["b"][r])
    obj = sum(Fraction(d["c"][i]) * x[i] for i in range(n))
    Bt = [[Fraction(d["col_coeff"](r, basis[i])) for r in range(m)] for i in range(m)]
    rhs = [Fraction(d["c"][basis[i]] if basis[i] < n else 0) for i in range(m)]
    y = gauss_solve(Bt, rhs)                       # y^T B = c_B
    worst, worstj = Fraction(0), None
    for j in range(N):
        cj = Fraction(d["c"][j]) if j < n else Fraction(0)
        red = cj - sum(y[r] * Fraction(d["col_coeff"](r, j)) for r in range(m))
        if red > worst:
            worst, worstj = red, j
    assert worst <= 0, ("dual infeasible: reduced cost", worstj, worst)
    for r in range(m):
        if r != d["mr"]:
            assert y[r] >= 0, ("dual sign condition", r, y[r])
    dual = sum(y[r] * d["b"][r] for r in range(m))
    assert dual == obj, ("duality gap", dual, obj)
    return dict(x=x, y=y, obj=obj, dual=dual)


def solve(k, M, verbose=True):
    d = build(k, M)
    xf = float_guess(d)
    basic = starting_basis(d, xf)
    rows = [[d["col_coeff"](r, j) for j in range(d["N"])] for r in range(d["m"])]
    obj = d["c"] + [0] * (d["N"] - d["n"])
    tab = Tab(rows, d["b"], obj, basic)
    tab.canonicalize()
    assert all(tab.T[i][tab.N] >= 0 for i in range(tab.m)), "starting basis not primal feasible"
    it = tab.run()
    x = tab.x()
    sol = exact_verify(d, tab.basis, x)
    if verbose:
        sys.stderr.write("k=%d M=%d pivots=%d\n" % (k, M, it))
    lam = sol["y"][: d["mr"]]
    mu = sol["y"][d["mr"]]
    nu = sol["y"][d["mr"] + 1:]
    cert = dict(k=k, M=M, obj=str(sol["obj"]), mu=str(mu),
                nu=[str(v) for v in nu], pivots=it,
                lam={str(d["roots"][r]): str(lam[r]) for r in range(d["mr"]) if lam[r] != 0},
                x={str((d["opts"][i]["u"], d["opts"][i]["s"])): str(v)
                   for i, v in enumerate(sol["x"][: d["n"]]) if v != 0})
    return d, sol, cert


def main():
    args = sys.argv[1:]
    cases = []
    if args and ":" in args[0]:
        for a in args:
            k, M = a.split(":")
            cases.append((int(k), int(M)))
    else:
        Ms = [int(a) for a in args] or list(range(203, 212))
        cases = [(129, M) for M in Ms]
    out = {}
    for k, M in cases:
        d, sol, cert = solve(k, M)
        key = "%d:%d" % (k, M)
        out[key] = cert
        V = k * (k - 1) + 1
        print("k=%3d M=%3d  EXACT LP MAX = %-12s = %-14.6f   V=%d  V-LP=%s" %
              (k, M, cert["obj"], float(sol["obj"]), V, V - sol["obj"]))
        fr = [str(v) for v in sol["x"][: d["n"]] if 0 < v < 1]
        print("    #pos x=%d  fractional components=%s  mu=%s  #nu>0=%d" %
              (sum(1 for v in sol["x"][: d["n"]] if v > 0), fr, cert["mu"],
               sum(1 for v in cert["nu"] if v != "0")))
    tag = "lpvalues.json" if cases[0][0] == 129 else "lpvalues_small.json"
    with open(tag, "w") as f:
        json.dump(out, f, indent=1, sort_keys=True)
    sys.stderr.write("wrote %s\n" % tag)


if __name__ == "__main__":
    main()
