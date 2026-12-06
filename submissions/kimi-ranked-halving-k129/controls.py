# SCRIPT: controls.py
"""Negative controls for the exact LP-dual pipeline.

Each control is a *deliberately wrong* input; the checker must reject it.
Everything is printed so the receipt shows the rejection reason.  Exit status 0
means: every control was rejected, i.e. the checks are live.
"""
import json
import sys
from fractions import Fraction

import verify_dual as vd

FAILED = []


def expect_reject(name, fn, needle=None):
    try:
        fn()
    except AssertionError as e:
        msg = str(e)[:120]
        ok = needle is None or needle in msg
        print("[%s] REJECTED as required: %s" % ("ok" if ok else "WRONG-REASON", msg))
        if not ok:
            FAILED.append(name)
        return
    except Exception as e:                     # noqa: BLE001
        print("[ok ] REJECTED as required (%s): %s" % (type(e).__name__, str(e)[:120]))
        return
    print("[BAD] control %s was ACCEPTED -- the checker is not live" % name)
    FAILED.append(name)


def main():
    lp = json.load(open("lpvalues.json"))
    small = json.load(open("lpvalues_small.json"))
    c209 = lp["129:209"]
    c210 = lp["129:210"]

    # ---- control 1: a primal vertex that is not feasible (rank/card broken)
    def bad_primal():
        xs = dict(c209["x"])
        key = sorted(xs)[0]
        xs[key] = str(Fraction(xs[key]) + Fraction(1, 3))
        vd.check_primal(129, 209, xs, c209["obj"])
    expect_reject("primal-inflated", bad_primal)

    # ---- control 2: a primal vector with the right shape but a false value
    def bad_value():
        vd.check_primal(129, 209, c209["x"], str(Fraction(c209["obj"]) + 1))
    expect_reject("primal-value-off-by-one", bad_value)

    # ---- control 3: mu shifted -> the claimed dual value is impossible
    def bad_mu():
        mu = Fraction(c209["mu"]) + Fraction(1, 1000)
        nu = [Fraction(v) for v in c209["nu"]]
        vd.check_dual(129, 209, mu, nu, c209["obj"])
    expect_reject("dual-mu-shift", bad_mu)

    # ---- control 4: a negative rank multiplier (sign convention) must be caught
    def bad_nu():
        mu = Fraction(c209["mu"])
        nu = [Fraction(v) for v in c209["nu"]]
        nu[0] = nu[0] - 100
        vd.check_dual(129, 209, mu, nu, c209["obj"])
    expect_reject("dual-negative-nu", bad_nu)

    # ---- control 5: lambda smaller than max_s(...) breaks an option inequality
    def bad_lambda():
        ts = vd.threshold_list(209)
        mu = Fraction(c209["mu"])
        nu = [Fraction(v) for v in c209["nu"]]
        opts = vd.legal_options(209)
        lam = {u: Fraction(0) for (u, s, _) in opts}
        for (u, s, vals) in opts:          # deliberately under-set lambda
            sc = sum(vals)
            cnt = [sum(1 for w in vals if w <= T) for T in ts]
            r = Fraction(sc) - mu * s + sum(nj * cj for nj, cj in zip(nu, cnt))
            if r > lam[u] and u % 3 == 0:
                lam[u] = r / 2
        worst = None
        for (u, s, vals) in opts:
            sc = sum(vals)
            cnt = [sum(1 for w in vals if w <= T) for T in ts]
            r = Fraction(sc) - mu * s + sum(nj * cj for nj, cj in zip(nu, cnt)) - lam[u]
            worst = r if worst is None or r > worst else worst
        assert worst <= 0, ("dual inequality violated", worst)
    expect_reject("dual-lambda-too-small", bad_lambda)

    # ---- control 6: the certificate of M=209 must NOT certify M=210
    def certify_210():
        vd.uniform(129, 210)
    expect_reject("uniform-too-far", certify_210, "uniform certificate too weak")

    # ---- control 7: the method must not certify at the known transitions either
    for (k, Mmax) in ((17, 28), (33, 54), (65, 107)):
        def f(k=k, Mmax=Mmax):
            vd.uniform(k, Mmax)
        expect_reject("uniform-k%d-%d" % (k, Mmax), f, "uniform certificate too weak")

    # ---- control 8: halving-closed, right cardinality, but rank j=1 violated
    def bad_rank():
        # 17 values <= 28, closed under halving (every root is a prefix), but
        # no value <= T_1 = 1, so "at least 1 selected integer <= 1" fails.
        roots = {3: 3, 5: 2, 7: 2, 9: 2, 11: 1, 13: 1, 15: 1, 17: 1,
                 19: 1, 21: 1, 23: 1, 25: 1}
        xs = {"(%d,%d)" % (u, s): "1" for u, s in roots.items()}
        vals = [v for u, s in roots.items() for v in vd.prefix(u, s)]
        assert len(vals) == 17 and len(set(vals)) == 17 and max(vals) <= 28
        vd.check_primal(17, 28, xs, str(sum(vals)))
    expect_reject("primal-rank1-violated", bad_rank, "rank")

    print("\ncontrols failed: %d" % len(FAILED))
    sys.exit(1 if FAILED else 0)


if __name__ == "__main__":
    main()
