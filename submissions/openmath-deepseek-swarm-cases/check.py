# SCRIPT: CHECK_01
#
# Five verdicts on each frozen swarm case, same frozen runs and constraints for
# all five: count-only, raw Hall, Hall after local duplicate filtering, weak
# joint coverage, strong exactly-once completion. Witness for every rejection.
#
# Run: python3 check.py
import itertools
from collections import Counter
from cases import CASES


def marks(gaps):
    m = [0]
    for g in gaps:
        m.append(m[-1] + g)
    return m


def vectors(case):
    """admissible parameter tuples; L+1 is the sentinel for 'any value > L'."""
    L = case["L"]; vs = case["vars"]; out = []
    for tup in itertools.product(range(1, L + 2), repeat=len(vs)):
        a = dict(zip(vs, tup)); ok = True
        for c in case["cons"]:
            if c[0] == "sum" and a[c[1]] + a[c[2]] != c[3]: ok = False
            if c[0] == "set" and sorted([a[c[1]], a[c[2]]]) != sorted(c[3]): ok = False
        if ok: out.append(a)
    return out


def geometry(case, a):
    """the runs' marks, all variables substituted"""
    runs = []
    for r in case["runs"]:
        runs.append(marks([a[g] if isinstance(g, str) else g for g in r]))
    return runs


def distances(case, a):
    """((run, i, j), d) for every pair"""
    out = []
    for r, m in enumerate(geometry(case, a)):
        for i in range(len(m)):
            for j in range(i + 1, len(m)):
                out.append(((r, i, j), m[j] - m[i]))
    return out


def analyse(case):
    L = case["L"]; A = vectors(case)
    pairs = set()
    for a in A:
        for p, _ in distances(case, a): pairs.add(p)
    # constant pairs (same distance for every vector) are 'placed'
    dist = {}
    for p in pairs:
        vals = {d for a in A for q, d in distances(case, a) if q == p}
        dist[p] = vals
    forced = {next(iter(dist[p])) for p in pairs if len(dist[p]) == 1 and next(iter(dist[p])) <= L}
    missing = [d for d in range(1, L + 1) if d not in forced]
    # slot relation: (d, pair) realisable
    rel = {(d, p) for a in A for p, d in distances(case, a) if d <= L and d in missing}
    # local duplicate filtering: keep (d,p) only if some vector realises it without
    # repeating a label <= L anywhere in the runs
    rel_f = set()
    for (d, p) in rel:
        for a in A:
            dd = dict(distances(case, a))
            if dd.get(p) != d: continue
            cnt = Counter(v for v in dd.values() if v <= L)
            if all(n == 1 for n in cnt.values()):
                rel_f.add((d, p)); break
    def hall(rel):
        edges = {}
        for (d, p) in rel: edges.setdefault(d, set()).add(p)
        # greedy augmenting (small instances)
        match = {}
        def aug(d, seen):
            for p in edges.get(d, ()):
                if p in seen: continue
                seen.add(p)
                if p not in match or aug(match[p], seen):
                    match[p] = d; return True
            return False
        ok = all(aug(d, set()) for d in missing)
        bad = None
        if not ok:
            for k in range(1, len(missing) + 1):
                for S in itertools.combinations(missing, k):
                    N = set().union(*[edges.get(d, set()) for d in S])
                    if len(N) < len(S): bad = (S, sorted(N)); break
                if bad: break
        return ok, bad, len(rel)
    h1, bad1, ne = hall(rel)
    h2, bad2, nef = hall(rel_f)
    # (4) and (5): report the best any single vector does, not the first failure.
    cov_best, cov_at, once_best, once_at = -1, None, -1, None
    for a in A:
        cnt = Counter(d for p, d in distances(case, a) if d <= L)
        cov = sum(1 for d in missing if cnt[d] >= 1)
        if cov > cov_best:
            cov_best, cov_at = cov, a
        once = sum(1 for d in range(1, L + 1) if cnt[d] == 1)
        if once > once_best:
            once_best, once_at = once, a
    weak = cov_at if cov_best == len(missing) else None
    strong = once_at if once_best == L else None
    return dict(L=L, u=case["u"], nvars=len(case["vars"]), nvec=len(A),
                forced=sorted(forced), missing=missing, edges=ne, edges_f=nef,
                count=ne >= len(missing), hall1=h1, bad1=bad1, hall2=h2, bad2=bad2,
                weak=weak, strong=strong, cov_best=cov_best, cov_at=cov_at,
                once_best=once_best, once_at=once_at)


def clause_free_m8(extra_gaps=(1, 11, 12, 13, 14, 15)):
    """m8 read without its closedness clause: a fresh run may be adjoined.

    The three declared runs at x = y = L + 1 realise exactly 2..10, so the fresh
    single-gap runs [1], [11], [12], [13], [14], [15] supply the rest, each label exactly
    once. This is why the clause is part of the case, and it is computed here rather
    than asserted in prose.
    """
    L = 15
    runs = [[2, 6, L + 1], [3, 7, L + 1], [4, 5]] + [[d] for d in extra_gaps]
    cnt = Counter()
    for r in runs:
        m = marks(r)
        for i in range(len(m)):
            for j in range(i + 1, len(m)):
                if m[j] - m[i] <= L:
                    cnt[m[j] - m[i]] += 1
    return runs, cnt


def exact_m8(counts):
    return all(counts[d] == 1 for d in range(1, 16))


def controls():
    """Negative controls: the folder must reject on each, or it is not checking."""
    ok = True
    c = {"id": "ctl-count", "L": 6, "u": 7, "runs": [[1], [1]], "vars": [], "cons": []}
    r = analyse(c)
    good = not r["count"]
    print("  control 1  count-only rejects a two-run fixture with labels 2..6 unrealisable: %s"
          % ("as required" if good else "WRONG"))
    ok = ok and good
    m2 = [x for x in CASES if x["id"] == "m2"][0]
    r2 = analyse(m2)
    good = r2["hall1"] and not r2["hall2"]
    print("  control 2  raw Hall accepts m2 and the duplicate filter then rejects it: %s"
          % ("as required" if good else "WRONG"))
    ok = ok and good
    _, missing_15 = clause_free_m8((1, 11, 12, 13, 14))
    good = missing_15[15] == 0 and not exact_m8(missing_15)
    print("  control 3  m8 clause-free witness without label 15 rejects: %s"
          % ("as required" if good else "WRONG"))
    return ok and good


def main():
    rows = []
    for case in CASES:
        r = analyse(case)
        rows.append((case["id"], r))
        print("=" * 78)
        print("case %s   L=%d u=%d   variables %d, admissible vectors %d"
              % (case["id"], r["L"], r["u"], r["nvars"], r["nvec"]))
        print("  forced labels : %s" % r["forced"])
        print("  missing labels: %s" % r["missing"])
        print("  (1) count-only            : %s  (%d edges vs %d labels)"
              % ("accept" if r["count"] else "REJECT", r["edges"], len(r["missing"])))
        print("  (2) raw Hall              : %s" % ("accept" if r["hall1"] else "REJECT"))
        if not r["hall1"]: print("      deficient Hall set: %s, neighbours %s" % r["bad1"])
        print("  (3) Hall after local dup  : %s  (%d edges after filtering)"
              % ("accept" if r["hall2"] else "REJECT", r["edges_f"]))
        if not r["hall2"]: print("      deficient Hall set: %s, neighbours %s" % r["bad2"])
        print("  (4) weak joint coverage   : %s  (max simultaneous coverage %d of %d missing)"
              % ("accept" if r["weak"] else "REJECT", r["cov_best"], len(r["missing"])))
        if not r["weak"]:
            cnt = Counter(d for p, d in distances(case, r["cov_at"]) if d <= r["L"])
            print("      best vector %s covers %s and misses %s"
                  % (r["cov_at"], sorted(d for d in r["missing"] if cnt[d] >= 1),
                     sorted(d for d in r["missing"] if cnt[d] == 0)))
        print("  (5) strong exactly-once   : %s  (max labels realised exactly once: %d of %d)"
              % ("accept" if r["strong"] else "REJECT", r["once_best"], r["L"]))
        if not r["strong"]:
            cnt = Counter(d for p, d in distances(case, r["once_at"]) if d <= r["L"])
            print("      best vector %s: missing %s, repeated %s"
                  % (r["once_at"], [d for d in range(1, r["L"] + 1) if cnt[d] == 0],
                     {d: n for d, n in sorted(cnt.items()) if n > 1}))
    print()
    print("-- m8 read without its closedness clause: a fresh run may be adjoined --")
    runs, cnt = clause_free_m8()
    exact = exact_m8(cnt)
    print("   runs %s" % runs)
    print("   every label 1..15 realised exactly once: %s" % exact)
    if not exact:
        print("   WRONG: the clause-free reading should complete the branch")
    print()
    print("-- negative controls --")
    controls_ok = controls()
    print()
    print("=" * 78)
    print("%-4s %-3s %-6s %-6s %-6s %-6s %-6s" % ("case", "L", "(1)", "(2)", "(3)", "(4)", "(5)"))
    for cid, r in rows:
        print("%-4s %-3d %-6s %-6s %-6s %-6s %-6s" % (
            cid, r["L"],
            "acc" if r["count"] else "REJ", "acc" if r["hall1"] else "REJ",
            "acc" if r["hall2"] else "REJ", "acc" if r["weak"] else "REJ",
            "acc" if r["strong"] else "REJ"))
    return exact and controls_ok


if __name__ == "__main__":
    import sys
    sys.exit(0 if main() else 1)
