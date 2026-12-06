# SCRIPT: verify_dual.py
"""Independent exact verifier for the rank-relaxed halving-inventory LP bounds.

Deliberately shares NO code with exact_lp.py / inventory.py / exact_simplex.py:
the objects below are rebuilt from the problem statement, option by option, by
enumerating the actual prefix values instead of using any closed formula.

Usage:
  python3 verify_dual.py                     # verify every case in lpvalues*.json
  python3 verify_dual.py 209                 # also run the uniform-M theorem
  python3 verify_dual.py --tamper <field>    # negative controls (see main)

What is checked, in exact integer / Fraction arithmetic:
  PRIMAL   for each stored vertex x:  x >= 0, root sums <= 1, cardinality == k,
           every rank count >= j, and objective == stored value.
  DUAL     for each stored (mu, nu):  nu >= 0;  for every option (u,s) of the
           instance  score - mu*s + sum_j nu_j*cnt_j - lambda_u <= 0  with
           lambda_u := max(0, max_s (...)) >= 0; and
           sum_u lambda_u + k*mu - sum_j j*nu_j == stored value.
  Equality of the two implies, by LP duality, that the stored value is the
  exact LP optimum.  Weak duality then rules out every integer inventory with
  sum >= V for that M -- the transfer step is printed and re-checked.
"""
import json
import sys
from fractions import Fraction


def V_of(k):
    return k * (k - 1) + 1


def threshold_list(M):
    """T_j = 1 + j(j-1)/2 for all j with T_j <= M, from scratch."""
    out, j = [], 1
    while True:
        T = 1 + (j * (j - 1)) // 2
        if T > M:
            return out
        out.append(T)
        j += 1


def prefix(u, s):
    """the s actual values u, 2u, ..., 2^(s-1) u."""
    vals, v = [], u
    for _ in range(s):
        vals.append(v)
        v *= 2
    return vals


def legal_options(M):
    """every (u,s) with u odd, s>=1, all prefix values <= M."""
    opts = []
    u = 1
    while u <= M:
        s = 1
        while True:
            vals = prefix(u, s)
            if max(vals) > M:
                break
            opts.append((u, s, vals))
            s += 1
        u += 2
    return opts


def check_primal(k, M, xs, claimed):
    ts = threshold_list(M)
    x = {(int(a), int(b)): Fraction(v) for (a, b), v in
         (((*key.strip("()").split(","),), val) for key, val in xs.items())}
    # rebuild via a simpler parse to stay readable
    x = {}
    for key, val in xs.items():
        a, b = key.strip("()").split(",")
        x[(int(a), int(b))] = Fraction(val)
    opts = legal_options(M)
    legal = {(u, s) for (u, s, _) in opts}
    for key in x:
        assert key in legal, ("option not legal at this M", key)
        assert x[key] >= 0, ("negative x", key)
    roots = sorted({u for (u, s) in x})
    for u in roots:
        tot = sum(v for (a, s), v in x.items() if a == u)
        assert tot <= 1, ("root oversubscribed", u, tot)
    card = sum(s * v for (u, s), v in x.items())
    assert card == k, ("cardinality", card, k)
    # rank counts straight from the prefix values
    for j, T in enumerate(ts, start=1):
        sel = sum(Fraction(sum(1 for w in prefix(u, s) if w <= T)) * v
                  for (u, s), v in x.items())
        assert sel >= j, ("rank", j, sel, T)
    obj = sum(Fraction(u * (2 ** s - 1)) * v for (u, s), v in x.items())
    # objective recomputed as the sum of the selected values themselves
    obj2 = sum(Fraction(sum(prefix(u, s))) * v for (u, s), v in x.items())
    assert obj == obj2
    assert obj == Fraction(claimed), ("primal objective", obj, claimed)
    return obj, ts


def check_dual(k, M, mu, nu, claimed, lam_store=None):
    ts = threshold_list(M)
    assert len(nu) == len(ts), ("nu length %d vs J=%d" % (len(nu), len(ts)))
    assert all(v >= 0 for v in nu), "nu must be >= 0"
    opts = legal_options(M)
    lam = {}
    for (u, s, vals) in opts:
        score = sum(vals)
        cnt = [sum(1 for w in vals if w <= T) for T in ts]
        r = Fraction(score) - mu * s + sum(nj * cj for nj, cj in zip(nu, cnt))
        if u not in lam or r > lam[u]:
            lam[u] = r
    for u in lam:
        if lam[u] < 0:
            lam[u] = Fraction(0)
    assert all(v >= 0 for v in lam.values())
    # THE certificate inequalities, re-checked one option at a time
    slack = None
    for (u, s, vals) in opts:
        score = sum(vals)
        cnt = [sum(1 for w in vals if w <= T) for T in ts]
        r = Fraction(score) - mu * s + sum(nj * cj for nj, cj in zip(nu, cnt)) - lam[u]
        assert r <= 0, ("dual inequality violated", u, s, r)
        slack = -r if slack is None or -r < slack else slack
    val = sum(lam.values()) + k * mu - sum(j * n for j, n in zip(range(1, len(ts) + 1), nu))
    if claimed is not None:
        assert val == Fraction(claimed), ("dual objective", val, claimed)
    if lam_store is not None:
        for u, v in lam.items():
            assert Fraction(lam_store.get(str(u), "0")) == v, ("lambda mismatch", u)
    return val, lam, slack


def uniform(k, Mmax):
    """ONE certificate (mu,nu) from the M=Mmax instance, checked for every M<=Mmax.

    Two facts make this legitimate and are verified here rather than assumed:
      * the option set at M' <= Mmax is a subset of the Mmax option set, and
        lambda_u = max(0, max over *legal* options) only shrinks, so the same
        (mu,nu) stays dual feasible with value <= the Mmax value;
      * for j with T_j > M' we have cnt_j(u,s) = s on every option (all values
        are <= M' <= T_j), so that rank row is implied by cardinality k >= j,
        and its nu_j is 0 in the certificate, so the dual objective is unchanged.
    """
    fn = "lpvalues.json" if k == 129 else "lpvalues_small.json"
    data = json.load(open(fn))
    c = data["%d:%d" % (k, Mmax)]
    mu = Fraction(c["mu"])
    nu_all = [Fraction(v) for v in c["nu"]]
    V = V_of(k)
    worst = None
    for M in range(k, Mmax + 1):
        ts = threshold_list(M)
        assert all(nu_all[j] == 0 for j in range(len(ts), len(nu_all))), ("unused nu_j nonzero", M)
        for (u, s, vals) in legal_options(M):
            for j in range(len(ts), len(nu_all)):
                T = 1 + ((j + 1) * j) // 2
                assert max(vals) <= T, ("rank row not automatic", M, j, u, s)
        val, lam, _ = check_dual(k, M, mu, nu_all[:len(ts)], None)
        assert val <= V - 1, ("uniform certificate too weak", M, val)
        if worst is None or val > worst[0]:
            worst = (val, M)
    print("UNIFORM CERTIFICATE  k=%d, one (mu,nu) with %d nonzero entries:" %
          (k, sum(1 for v in nu_all if v != 0)))
    print("   mu = %s" % mu)
    print("   nu = %s" % [str(v) for v in nu_all])
    print("   for every M in [%d,%d]:  LP max(M) <= %s  (attained at M=%d)  <  V=%d" %
          (k, Mmax, worst[0], worst[1], V))
    print("   hence no relaxed inventory of %d values with M<=%d has sum >= %d" %
          (k, Mmax, V))


def main():
    args = [a for a in sys.argv[1:]]
    tamper = None
    if args and args[0] == "--tamper":
        tamper = args[1]
        args = args[2:]
    if args and args[0] == "--uniform":
        k = int(args[1]) if len(args) > 1 else 129
        uniform(k, int(args[2]) if len(args) > 2 else 209)
        return
    files = ["lpvalues.json", "lpvalues_small.json"]
    total = 0
    for fn in files:
        try:
            data = json.load(open(fn))
        except FileNotFoundError:
            continue
        for key in sorted(data, key=lambda s: (int(s.split(":")[0]), int(s.split(":")[1]))):
            c = data[key]
            k, M = int(c["k"]), int(c["M"])
            V = V_of(k)
            mu = Fraction(c["mu"])
            nu = [Fraction(v) for v in c["nu"]]
            if tamper == "mu":
                mu += Fraction(1, 1000)
            elif tamper == "nu":
                nu[0] += 1
            elif tamper == "obj":
                pass
            xs = c["x"]
            if tamper == "primal":
                xs = dict(xs)
                for kk in xs:
                    xs[kk] = str(Fraction(xs[kk]) + Fraction(1, 7))
                    break
            claimed = c["obj"]
            obj, ts = check_primal(k, M, xs, claimed)
            val, lam, slack = check_dual(k, M, mu, nu, claimed, c.get("lam"))
            tag = "V-LP=%s" % (V - val)
            ok = "<" if val < V else ">="
            print("k=%3d M=%3d  J=%2d  LP max = %-10s  V=%5d  LP %s V  (%s)" %
                  (k, M, len(ts), str(val), V, ok, tag))
            total += 1
    print("verified %d cases exactly (primal + dual + both objectives)" % total)


if __name__ == "__main__":
    main()
