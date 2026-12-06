# SCRIPT: verify.py
"""Independent exact verifier for labelled covers (no search: pure enumeration).

A *labelled cover of 1..L by runs*: runs are lists of positive integer gaps; the
multiset of all interval sums <= L, over all runs, must be exactly {1,...,L} with
each value once.  We enumerate every interval of every run, keep the sums <= L,
and compare the counted multiset with {1,...,L}.

Usage:  python3 verify.py witnesses.json
Each case: {"label":..., "L":..., "runs":[[g,...],...], "marks":[...] (optional)}.
A case whose label contains "NEGCTL" must FAIL to cover its L (negative control).
"""
import sys, json

def cover_data(runs, L):
    sums, longs = [], 0
    for r in runs:
        n = len(r)
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += r[j]
                if s <= L: sums.append(s)
                else: longs += 1
    return sums, longs

def check(runs, L):
    sums, longs = cover_data(runs, L)
    cnt = {}
    for s in sums: cnt[s] = cnt.get(s, 0) + 1
    ok = (len(sums) == L and sorted(cnt) == list(range(1, L+1))
          and all(v == 1 for v in cnt.values()))
    gaps = [g for r in runs for g in r]
    return dict(ok=ok, gaps=len(gaps), marks=len(gaps)+len(runs), pairs=len(sums)+longs,
                short=len(sums), long=longs, span=sum(sum(r) for r in runs))

def main(path):
    cases = json.load(open(path))
    bad = 0
    for c in cases:
        L, runs = c["L"], c["runs"]
        gapcheck = [[runs[k][i+1]-runs[k][i] for i in range(len(runs[k])-1)] for k in range(len(runs))]
        if "marks" in c:                      # marks must regenerate the runs
            m = c["marks"]
            assert runs == [[m[i+1]-m[i] for i in range(len(m)-1)]], f"marks/runs mismatch {c['label']}"
        d = check(runs, L)
        expect_ok = "NEGCTL" not in c["label"]
        good = (d["ok"] == expect_ok)
        bad += (not good)
        print(json.dumps({**d, "label": c["label"], "L": L, "expected": expect_ok,
                          "PASS": good}))
    print("ALL_CHECKS_PASS" if bad == 0 else f"{bad} CHECK(S) FAILED")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "witnesses.json"))
