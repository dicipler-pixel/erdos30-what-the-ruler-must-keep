#!/usr/bin/env python3
# SCRIPT: verify_addresses.py -- literal raw-window and certificate checks.
from itertools import combinations
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WITNESSES = {
    16: [23, 37, 46, 74, 91, 92, 117, 155, 182, 234],
    32: [1, 2, 4, 8, 16, 55, 64, 110, 349, 698, 703, 755, 793],
    64: [432, 2604, 2468, 2506, 371, 2508, 2647, 627, 2679, 2406, 2682, 617,
         2707, 651, 742, 2833, 2774, 775, 2394],
}


def load(q):
    parts = Path(f'{ROOT}/data/data_q{q}.txt').read_text().split()
    v,k,l,g,declared_start = map(int, parts[:5])
    D = list(map(int, parts[5:5+k]))
    W = list(map(int, parts[5+k:]))
    assert len(D) == k == len(set(D)) == q+1
    assert D == sorted(D) and len(W) == l
    assert max((D[(i+1) % k]-D[i]) % v for i in range(k)) == g
    start = next((a for a in D if (a+g) % v in D), None)
    assert start == declared_start, (q, declared_start, start, g)
    assert W == [(start+j) % v for j in range(1,g)]
    differences = [(b-a) % v for b in D for a in D if b != a]
    assert len(set(differences)) == len(differences) == v-1 == k*(k-1)
    assert all(d != 0 for d in differences)
    assert {(2*x) % v for x in D} == set(D)
    assert not set(W)&set(D)
    for x in W:
        ordered = [(b,c,(b+c-x) % v) for b in D for c in D if (b+c-x) % v in D]
        assert len(ordered) == k
    return v,D,W


def triples(S):
    for b in S:
        for c in S:
            for d in S:
                yield b,c,d


def cover(v,W,S):
    out=set()
    for b,c,d in triples(S):
        x=(b+c-d) % v
        if x in W and c != d and x not in (b,c,d):
            out.add(x)
    return out


def old_bound(s):
    return s*s*(s+1)//2


def sharp_bound(s):
    return s*s*(s-1)//2


if __name__ == '__main__':
    for q, S in WITNESSES.items():
        v,D,W = load(q)
        assert len(S) == len(set(S)) and set(S) <= set(D)
        covered = cover(v, set(W), S)
        assert covered == set(W), (q,len(covered),len(W),set(W)-covered)
        if q in (32,64):
            special = 349 if q == 32 else 432
            assert special in S
            reduced=set(S)-{special}
            assert reduced != set(S)
            assert cover(v,set(W),reduced) != set(W)
        L=len(W)
        exact = next(s for s in range(1,L+1) if sharp_bound(s) >= L)
        generic = next(s for s in range(1,L+1) if old_bound(s) >= L)
        print(f'q={q}: v={v}, window={L}, planar raw set, doubling invariant, '
              f'certificates per address={q+1}, witness marks={len(S)}, coverage complete')
        print(f'q={q}: displayed-only floor={generic}, planar-exterior floor={exact}; '
              f'sharp inequality t^2(t-1)/2={sharp_bound(exact)} >= {L}, '
              f'predecessor={sharp_bound(exact-1)} < {L}')
    # Independent direct exhaustive order-16 control. Since W excludes D,
    # unrestricted certificates give exactly the same coverage interpretation.
    v,D,W = load(16)
    pos = {x:i for i,x in enumerate(W)}
    all_windows = (1 << len(W)) - 1
    def coverage(S):
        mask = 0
        for b in S:
            for c in S:
                for d in S:
                    p = pos.get((b+c-d) % v)
                    if p is not None:
                        mask |= 1 << p
        return mask
    total = 0
    for size in range(1,10):
        assert not any(coverage([D[i] for i in subset]) == all_windows
                       for subset in combinations(range(len(D)),size))
        total += comb(len(D),size)
    assert comb(len(D),8) == comb(len(D),9) == 24310
    assert total == sum(comb(len(D),n) for n in range(1,10))
    # This is sizes 1..9, with every candidate visited by the actual search.
    assert total == sum(1 for n in range(1,10) for _ in combinations(D,n))
    print(f'EXHAUSTIVE q=16: all {total} candidate subsets of size <=9 fail; literal 10-set passes')

    # Integer arithmetic for the exact sharper bound and the cube-root corollary.
    for s in range(501):
        assert 2 * sharp_bound(s) == s*s*(s-1)
        assert sharp_bound(s) <= s**3/2
    # Small nonempty window: two marks suffice; a universal c(W) >= 3 is false.
    planar7 = {1,2,4}
    assert {(b-a) % 7 for b in planar7 for a in planar7 if b != a} == {1,2,3,4,5,6}
    assert all(cover(7, {3}, [a]) != {3} for a in planar7)
    assert cover(7, {3}, [1,2]) == {3}, "the identity 2+2-1 = 3 mod 7"
    print('NONEMPTY WINDOW CONTROL q=2: D={1,2,4} (mod 7), W={3}, S={1,2}, c=2 by 2+2-1=3 mod 7')
    print('ALL THREE LITERAL WITNESS SETS, COUNTING FLOORS, AND THE TWO-MARK CONTROL PASSED')
