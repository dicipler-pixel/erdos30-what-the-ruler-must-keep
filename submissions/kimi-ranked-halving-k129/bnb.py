# SCRIPT: bnb.py
"""Exact branch-and-bound for the INTEGER rank-relaxed halving inventory.

Node = a set of remaining options plus a remaining cardinality k' and remaining
rank requirements j'_t.  Bounds are the *exact* LP optimum (Fraction simplex,
verified primal+dual), so every prune is certified by an exact dual vector and
every leaf with value < V really contains no integer inventory of sum >= V.

Branching on a fractional vertex component x_{u,s} (0 < x < 1):
    child A: x_{u,s} = 0            (forbid option (u,s))
    child B: root u takes option s  (substitute x_{u,s}=1, drop the rest)

Infeasible node LPs are decided by an exact phase-1 (min sum of artificials);
a node is only pruned when phase-1 optimum is EXACTLY > 0.

Usage: python3 bnb.py M [M2 ...]      (k=129 fixed)
"""
import json
import os
import sys
from fractions import Fraction

from exact_simplex import Tab
from inventory import options

K = int(__import__("os").environ.get("BNB_KMOD", "129"))
V = K * (K - 1) + 1            # 16513 for k=129


def make_node(k, M, opts, T, jprime):
    """rows for:  root sums <= 1 ; sum card x = k ; sum cnt_t x >= jprime[t]"""
    roots = sorted({o["u"] for o in opts})
    ridx = {u: i for i, u in enumerate(roots)}
    n = len(opts)
    mr, mj = len(roots), len(T)
    rank_t = [t for t in range(mj) if jprime[t] >= 1]
    m = mr + 1 + len(rank_t)
    A = [[0] * n for _ in range(m)]
    b = [0] * m
    for i, o in enumerate(opts):
        A[ridx[o["u"]]][i] += 1
    for r in range(mr):
        b[r] = 1
    for i, o in enumerate(opts):
        A[mr][i] = o["card"]
    b[mr] = k
    for t_i, t in enumerate(rank_t):
        for i, o in enumerate(opts):
            A[mr + 1 + t_i][i] = -o["counts"][t]
        b[mr + 1 + t_i] = -jprime[t]
    c = [o["score"] for o in opts]
    slack_rows = [r for r in range(m) if r != mr]
    slack_col_of_row = {r: n + t for t, r in enumerate(slack_rows)}
    N = n + len(slack_rows)

    def col_coeff(r, j):
        if j < n:
            return A[r][j]
        return 1 if slack_rows[j - n] == r else 0

    return dict(k=k, M=M, T=T, opts=opts, roots=roots, ridx=ridx, A=A, b=b, c=c,
                n=n, m=m, mr=mr, mj=mj, N=N, slack_rows=slack_rows,
                rank_t=rank_t, col_coeff=col_coeff)


def solve_lp(d, guess=None):
    """exact LP optimum of the node, or None if exactly infeasible."""
    import numpy as np
    from scipy.optimize import linprog
    n, m, N = d["n"], d["m"], d["N"]
    if n == 0:
        return None
    A = np.array(d["A"], float)
    b = np.array(d["b"], float)
    ub = [r for r in range(m) if r != d["mr"]]
    eq = [d["mr"]]
    res = linprog(np.array([-float(v) for v in d["c"]]), A_ub=A[ub], b_ub=b[ub],
                  A_eq=A[eq], b_eq=b[eq], bounds=[(0, None)] * n, method="highs")
    if res.status == 2:          # HiGHS says infeasible -> exact certificate below
        return ("infeasible", res)
    assert res.status == 0, res.message
    xf = res.x
    # exact rank-completion basis from the float guess
    tol = 1e-7
    pos_x = [j for j in range(n) if xf[j] > tol]
    pos_s = []
    for t, r in enumerate(d["slack_rows"]):
        slack = d["b"][r] - sum(d["col_coeff"](r, i) * xf[i] for i in range(n))
        if slack > tol:
            pos_s.append(n + t)
    rest_x = [j for j in range(n) if j not in set(pos_x)]
    rest_s = [n + t for t in range(len(d["slack_rows"])) if (n + t) not in set(pos_s)]
    cols, ech, used = [], [], set()
    seen = set()
    for j in pos_x + pos_s + rest_x + rest_s:
        if j in used:
            continue
        v = [Fraction(d["col_coeff"](r, j)) for r in range(m)]
        for (pr, pv) in ech:
            if v[pr] != 0:
                f = v[pr]
                v = [a - f * bb for a, bb in zip(v, pv)]
        piv = next((r for r in range(m) if v[r] != 0), None)
        if piv is None:
            continue
        ech.append((piv, [a / v[piv] for a in v]))
        cols.append(j)
        used.add(j)
        if len(cols) == m:
            break
    if len(cols) != m:
        return ("degenerate-basis", None)
    rows = [[d["col_coeff"](r, j) for j in range(N)] for r in range(m)]
    obj = d["c"] + [0] * (N - n)
    tab = Tab(rows, d["b"], obj, cols)
    tab.canonicalize()
    if any(tab.T[i][tab.N] < 0 for i in range(tab.m)):
        return ("bad-start", None)
    tab.run()
    x = tab.x()
    sol = verify(d, tab.basis, x)
    return ("ok", sol)


def verify(d, basis, x):
    n, m, N = d["n"], d["m"], d["N"]
    assert all(v >= 0 for v in x)
    for r in range(m):
        lhs = sum(Fraction(d["col_coeff"](r, j)) * x[j] for j in range(N))
        assert lhs == d["b"][r], ("row", r, lhs, d["b"][r])
    obj = sum(Fraction(d["c"][i]) * x[i] for i in range(n))
    Bt = [[Fraction(d["col_coeff"](r, basis[i])) for r in range(m)] for i in range(m)]
    rhs = [Fraction(d["c"][basis[i]] if basis[i] < n else 0) for i in range(m)]
    y = gauss(Bt, rhs)
    for j in range(N):
        cj = Fraction(d["c"][j]) if j < n else Fraction(0)
        red = cj - sum(y[r] * Fraction(d["col_coeff"](r, j)) for r in range(m))
        assert red <= 0, ("dual", j, red)
    for r in range(m):
        if r != d["mr"]:
            assert y[r] >= 0, ("sign", r, y[r])
    dual = sum(y[r] * d["b"][r] for r in range(m))
    assert dual == obj, ("gap", dual, obj)
    return dict(x=x, y=y, obj=obj)


def gauss(B, rhs):
    m = len(B)
    M = [row[:] + [rhs[i]] for i, row in enumerate(B)]
    for col in range(m):
        piv = next((r for r in range(col, m) if M[r][col] != 0), None)
        assert piv is not None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [v / pv for v in M[col]]
        for r in range(m):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [a - f * bb for a, bb in zip(M[r], M[col])]
    return [M[i][m] for i in range(m)]


def phase1(d):
    """Exact feasibility test.  Returns (optimum, feasible?) with optimum exact."""
    n, m, N = d["n"], d["m"], d["N"]
    # variables: x (n), slacks for root rows (mr, coefficient +1),
    # slacks for rank rows (coefficient -1, with artificial), artificial for
    # the cardinality row and one per rank row.
    nrank = len(d["rank_t"])
    nslack_rank = nrank
    nart = 1 + nrank
    Nt = n + d["mr"] + nslack_rank + nart
    rows = []
    rhs = []
    basis = []
    # root rows
    for r in range(d["mr"]):
        row = [0] * Nt
        for j in range(n):
            row[j] = d["A"][r][j]
        row[n + r] = 1
        rows.append(row)
        rhs.append(d["b"][r])
        basis.append(n + r)
    # cardinality row with artificial
    row = [0] * Nt
    for j in range(n):
        row[j] = d["A"][d["mr"]][j]
    col = n + d["mr"] + nslack_rank
    row[col] = 1
    rows.append(row)
    rhs.append(d["b"][d["mr"]])
    basis.append(col)
    # rank rows: sum cnt x - s + A = j'
    for t_i in range(nrank):
        r = d["mr"] + 1 + t_i
        row = [0] * Nt
        for j in range(n):
            row[j] = -d["A"][r][j]         # = sum cnt x
        row[n + d["mr"] + t_i] = -1        # - s
        a = n + d["mr"] + nslack_rank + 1 + t_i
        row[a] = 1
        rows.append(row)
        rhs.append(-d["b"][r])             # = j'
        basis.append(a)
    obj = [0] * (n + d["mr"] + nslack_rank) + [1] * nart
    tab = Tab(rows, rhs, obj, basis)
    tab.canonicalize()
    assert all(tab.T[i][tab.N] >= 0 for i in range(tab.m))
    tab.run()
    val = tab.value()          # max of -sum artificials ; feasible iff val == 0
    return -val


def bnb_feas(M, target, node_budget=200000, verbose=True):
    """Does an integer inventory at this M have sum >= target?  Complete search:
    a node is pruned only when forced value + floor(node LP max) < target, and
    the node LP uses the REMAINING rank demand jp (not the full target j)."""
    T, opts = options(M)
    J = len(T)
    stack = [dict(k=K, forced={}, forbid=set())]
    nodes = 0
    pruned = 0
    best = -1
    while stack:
        node = stack.pop()
        nodes += 1
        if nodes > node_budget:
            return dict(M=M, target=target, status="budget", nodes=nodes)
        forced = node["forced"]
        forbid = node["forbid"]
        o = [x for x in opts
             if (x["u"], x["s"]) not in forbid and x["u"] not in forced]
        k = K - sum(forced.values())
        jp = [j + 1 - sum(x["counts"][j] for x in opts
                          if x["u"] in forced and x["s"] == forced[x["u"]])
              for j in range(J)]
        fval = sum(u * ((1 << s) - 1) for u, s in forced.items())
        if k == 0:
            if all(jq <= 0 for jq in jp) and fval >= target:
                vals = []
                for u, ss in forced.items():
                    vals.extend([u * (1 << i) for i in range(ss)])
                return dict(M=M, target=target, status="feasible", nodes=nodes,
                            value=fval, sel=dict(forced))
            pruned += 1
            continue
        if k < 0 or not o:
            pruned += 1
            continue
        cap = sum(max(x["s"] for x in o if x["u"] == u) for u in {x["u"] for x in o})
        if cap < k:
            pruned += 1
            continue
        d = make_node(k, M, o, T, jp)
        status, sol = solve_lp(d)
        if status != "ok":
            p1 = phase1(d)
            assert p1 > 0, ("node LP %s but exactly feasible (phase1=%s)" % (status, p1))
            pruned += 1
            continue
        val = sol["obj"]
        if fval + val.numerator // val.denominator < target:
            pruned += 1
            continue
        x = sol["x"][: d["n"]]
        fr = [(i, v) for i, v in enumerate(x) if 0 < v < 1]
        if not fr:
            sel = dict(forced)
            for i, v in enumerate(x):
                if v == 1:
                    sel[o[i]["u"]] = o[i]["s"]
            v = sum(u * ((1 << s) - 1) for u, s in sel.items())
            assert v == fval + val, (v, fval, val)
            if v >= target:
                return dict(M=M, target=target, status="feasible", nodes=nodes,
                            value=v, sel=sel)
            pruned += 1
            continue
        i, v = max(fr, key=lambda t: min(t[1], 1 - t[1]))
        u, s = o[i]["u"], o[i]["s"]
        a = dict(node)
        a["forbid"] = forbid | {(u, s)}
        b = dict(node)
        b["forced"] = dict(forced)
        b["forced"][u] = s
        stack.append(a)
        stack.append(b)
    return dict(M=M, target=target, status="infeasible", nodes=nodes)


def bnb_max(M, node_budget=100000, verbose=True, order="most"):
    """Exact MAXIMUM sum over integer inventories at this M.

    Node bound = exact LP optimum of the node.  An integer solution in a node has
    value <= floor(LP value), so a node is pruned when floor(LP) <= best.  When the
    node's LP vertex is integral it attains the node bound, so it is optimal for
    the node.  A finished tree therefore PROVES the exact integer maximum.
    """
    T, opts = options(M)
    J = len(T)
    stack = [dict(k=K, forced={}, forbid=set())]
    nodes = 0
    best = 0
    best_sel = {}
    pruned = 0
    prunebound = -1
    infeas_nodes = 0
    while stack:
        node = stack.pop()
        nodes += 1
        if nodes > node_budget:
            return dict(M=M, status="budget", nodes=nodes, best=best, sel=best_sel)
        forced = node["forced"]
        forbid = node["forbid"]
        o = [x for x in opts
             if (x["u"], x["s"]) not in forbid and x["u"] not in forced]
        k = K - sum(forced.values())
        jp = [j + 1 - sum(x["counts"][j] for x in opts
                          if x["u"] in forced and x["s"] == forced[x["u"]])
              for j in range(J)]
        if k == 0:
            # no more values may be added: the forced part must itself satisfy
            # every remaining rank row, otherwise this node is infeasible
            if all(jq <= 0 for jq in jp):
                v = sum(u * ((1 << s) - 1) for u, s in forced.items())
                vals = []
                for u, ss in forced.items():
                    vals.extend([u * (1 << i) for i in range(ss)])
                T2 = T
                for j, t in enumerate(T2, start=1):
                    assert sum(1 for w in vals if w <= t) >= j, "k=0 node rank"
                if v > best:
                    best, best_sel = v, dict(forced)
            pruned += 1
            continue
        if k < 0 or not o:
            pruned += 1
            continue
        cap = sum(max(x["s"] for x in o if x["u"] == u) for u in {x["u"] for x in o})
        if cap < k:
            pruned += 1
            continue
        d = make_node(k, M, o, T, jp)
        status, sol = solve_lp(d)
        if os.environ.get("BNB_TRACE"):
            print("   node %3d: forced=%s forbid=%s k'=%d  k=%d cols=%d" %
                  (nodes, dict(sorted(forced.items())), sorted(forbid), k, K, d["n"]), end="")
        if status != "ok":
            p1 = phase1(d)
            assert p1 > 0, ("node LP %s but exactly feasible (phase1=%s)" % (status, p1))
            infeas_nodes += 1
            pruned += 1
            continue
        val = sol["obj"]
        fval = sum(u * ((1 << s) - 1) for u, s in forced.items())
        if os.environ.get("BNB_TRACE"):
            print("  LP=%s + forced %d -> bound %d" %
                  (val, fval, fval + val.numerator // val.denominator))
        if fval + val.numerator // val.denominator <= best:
            pruned += 1
            prunebound = max(prunebound, fval + val.numerator // val.denominator)
            continue
        x = sol["x"][: d["n"]]
        fr = [(i, v) for i, v in enumerate(x) if 0 < v < 1]
        if os.environ.get("BNB_TRACE"):
            print("      fractional: %s" % [(o[i]["u"], o[i]["s"], str(v)) for i, v in fr])
        if not fr:
            sel = dict(forced)
            for i, v in enumerate(x):
                if v == 1:
                    sel[o[i]["u"]] = o[i]["s"]
            v = sum(u * ((1 << s) - 1) for u, s in sel.items())
            assert v == fval + val, (v, fval, val)
            if v > best:
                best, best_sel = v, sel
            pruned += 1
            continue
        if order == "most":
            i, v = max(fr, key=lambda t: min(t[1], 1 - t[1]))
        else:                                   # "first": lowest option index
            i, v = fr[0]
        u, s = o[i]["u"], o[i]["s"]
        a = dict(node)
        a["forbid"] = forbid | {(u, s)}
        b = dict(node)
        b["forced"] = dict(forced)
        b["forced"][u] = s
        if order == "most":
            stack.append(a)
            stack.append(b)
        else:
            stack.append(b)
            stack.append(a)
        if verbose and nodes % 50 == 0:
            print("  M=%d node %d  best=%d  open=%d" % (M, nodes, best, len(stack)))
    return dict(M=M, status="optimal", nodes=nodes, best=best, sel=best_sel,
                pruned=pruned, prunebound=prunebound, infeas=infeas_nodes)


def main():
    args = sys.argv[1:]
    pairs = [(int(a.split(":")[0]), int(a.split(":")[1])) for a in args if ":" in a]
    Ms = [int(a) for a in args if ":" not in a]
    if pairs:
        for M, target in pairs:
            r = bnb_feas(M, target)
            print("M=%d target=%d  exists inventory with sum >= target: %s  (nodes=%d)" %
                  (M, target, r["status"].upper(), r["nodes"]))
            if r["status"] == "feasible":
                vals = []
                for u, ss in r["sel"].items():
                    vals.extend([u * (1 << i) for i in range(ss)])
                import witness as W
                tot = W.check_inventory(K, M, sorted(vals), verbose=False)
                assert tot == r["value"] >= target
                print("    witness re-checked from the raw set: sum=%d (>= %d)" % (tot, target))
        if not Ms:
            return
    for M in (Ms or [210]):
        r = bnb_max(M, order=("first" if os.environ.get("BNB_ORDER") == "first" else "most"))
        print("M=%d  EXACT INTEGER MAX = %s   status=%s nodes=%d" %
              (M, r["best"], r["status"], r["nodes"]))
        if r["status"] == "optimal":
            vals = []
            for u, s in r["sel"].items():
                vals.extend([u * (1 << i) for i in range(s)])
            import witness as W
            tot = W.check_inventory(K, M, sorted(vals), verbose=False)
            assert tot == r["best"], (tot, r["best"])
            print("    witness re-checked from the raw set: sum=%d, V-sum=%d" %
                  (tot, V - tot))
            print("    audit: nodes=%d pruned=%d infeasible-node-LPs=%d "
                  "max bound over pruned tree=%d (<= best=%d), all node LPs "
                  "exactly verified" % (r["nodes"], r["pruned"], r["infeas"],
                                        r["prunebound"], r["best"]))
            print("    selection {u: s}: %s" % dict(sorted(r["sel"].items())))
        with open("bnb_results.json", "a") as f:
            json.dump({str(M): dict(status=r["status"], nodes=r["nodes"],
                                    best=r["best"],
                                    sel={str(u): s for u, s in sorted(r["sel"].items())})}, f)
            f.write("\n")


if __name__ == "__main__":
    main()
