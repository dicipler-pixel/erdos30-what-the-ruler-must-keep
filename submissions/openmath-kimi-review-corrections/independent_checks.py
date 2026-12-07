#!/usr/bin/env python3
# SCRIPT: independent_checks.py -- independent finite checks for the correction note.
"""Independent finite checks for the five reviewed Kimi submissions.

No imports from the submitted code.  Search routines below intentionally use
simple, direct enumeration.  The L=48 staircase exclusion is NOT recomputed.
"""
from itertools import product
from pathlib import Path
import json


def planar(v, marks):
    d = [(x-y) % v for x in marks for y in marks if x != y]
    return len(d) == len(set(d)) == v-1 and 0 not in d


def max_gap(v, marks):
    a = sorted(marks)
    return max([a[i+1]-a[i] for i in range(len(a)-1)] + [a[0]+v-a[-1]])


def arc_identity(v, marks):
    a = sorted(marks)
    k = len(a)
    gaps = [a[i+1]-a[i] for i in range(k-1)] + [a[0]+v-a[-1]]
    sums = []
    for i in range(k):
        z = 0
        for m in range(k-1):
            z += gaps[(i+m) % k]
            sums.append(z % v)
    return len(sums) == v-1 and set(sums) == set(range(1, v))


def exclusion_identity(v, marks):
    D = set(marks)
    k = len(D)
    for x in range(v):
        triples = [(b,c,d) for b in D for c in D for d in D
                   if (b+c-d-x) % v == 0]
        R = len(triples)
        W = sum(c != d and x not in (b,c,d) for b,c,d in triples)
        assert R == k + (k-1)*(x in D), (v,x,R)
        assert W == k*(x not in D), (v,x,W)


def census(q,p):
    """Unpruned enumeration of every <p>-orbit union of size q+1."""
    v = q*q+q+1
    k = q+1
    unseen = set(range(v))
    orbits = []
    while unseen:
        x = min(unseen)
        o=[]; y=x
        while y not in o:
            o.append(y); unseen.discard(y); y = p*y % v
        orbits.append(o)
    candidates=0; good=[]
    chosen=[]
    def rec(i,n):
        nonlocal candidates
        if n == k:
            candidates += 1
            marks = tuple(sorted(chosen))
            if planar(v,marks): good.append(marks)
            return
        # No planarity or orbit-specific pruning: every size-k union is visited.
        for j in range(i,len(orbits)):
            o=orbits[j]
            if n+len(o) <= k:
                chosen.extend(o); rec(j+1,n+len(o)); del chosen[-len(o):]
    rec(0,0)
    assert all(arc_identity(v,s) for s in good)
    return candidates,good,min(map(lambda s:max_gap(v,s),good))


def labels_of_runs(runs,L):
    ans=[]
    for run in runs:
        for i in range(len(run)):
            z=0
            for j in range(i,len(run)):
                z += run[j]
                if z <= L: ans.append(z)
    return sorted(ans)


def brute_single_run(L,H):
    """Unpruned L**H enumeration; feasible only at these small controls."""
    witnesses=[]
    for gaps in product(range(1,L+1),repeat=H):
        if labels_of_runs([gaps],L) == list(range(1,L+1)):
            witnesses.append(gaps)
    return witnesses


def exhaustive_rank_inventory(k,M):
    """Enumerate every odd-root chain prefix and test ranks on raw elements."""
    channels=[]
    for u in range(1,M+1,2):
        vals=[]; x=u
        while x <= M:
            vals.append(x); x*=2
        channels.append((u,vals))
    thresholds=[(j,1+j*(j-1)//2) for j in range(1,k+1)
                if 1+j*(j-1)//2 <= M]
    best=-1; witness=None; chosen=[]
    def legal(a):
        return all(sum(x <= T for x in a) >= j for j,T in thresholds)
    def rec(i):
        nonlocal best,witness
        if len(chosen)>k:return
        if i==len(channels):
            if len(chosen)==k and legal(chosen):
                z=sum(chosen)
                if z>best:best=z;witness=sorted(chosen)
            return
        u,vals=channels[i]
        rec(i+1)  # empty prefix
        for x in vals:
            chosen.append(x)
            rec(i+1)  # the accumulated values in this root are always a prefix
        del chosen[-len(vals):]
    rec(0)
    assert witness is not None and legal(witness)
    assert len(set(witness))==k and max(witness)<=M
    assert all(x%2 or x//2 in witness for x in witness)
    # Negative controls against the raw witness checker: removing 1 breaks the
    # first rank condition, and doubling a largest odd value breaks the cap.
    assert not legal([x for x in witness if x != 1])
    return best,witness


def singer_odd_address_checks():
    # Actual q=2 Singer/planar set. Through-zero gap is 4 -> 1: A=1, B=3.
    E={1,2,4};v=7
    assert planar(v,E) and {(2*x)%v for x in E}==E and 0 not in E
    A,B=1,3
    interior=list(range(-B+1,A))
    odds=[x for x in interior if x%2]
    assert interior==[-2,-1,0] and odds==[-1]
    L=A+B
    print(f'q=2 through-zero gap: L={L}, interior={interior}, odd_addresses={odds}')
    print(f'README claims L/2={L//2}; direct count and corrected L/2-1={len(odds)}')
    assert len(odds)==L//2-1 != L//2
    # Unqualified singleton counterexample already singled out in REVIEW.md.
    E={3,6,7,12,14};v=21
    assert planar(v,E) and {(2*x)%v for x in E}==E and 0 not in E
    I=[13]
    assert all(x%2 or x//2 in I for x in I) and 0 not in I
    print('q=4 singleton odd-gap counterexample to Lemma 1(4): PASS')
    # The empty interior of an adjacent-mark gap is a second vacuous case.
    empty=[]
    assert all(x%2 or x//2 in empty for x in empty) and 0 not in empty
    print('q=4 adjacent marks 6,7 give the additional empty-interior vacuous case: PASS')
    # General elementary formula, independently tested for small odd A,B.
    for A in range(1,32,2):
        for B in range(1,32,2):
            I=range(-B+1,A)
            assert sum(x%2 != 0 for x in I)==(A+B)//2-1
    # The code's sum(g^2)/v is length-biased.  It is distinct from either
    # strict-interior uniform-address convention used by L0/L1 in the text.
    gaps=[2-1,4-2,1+7-4]
    sumsq=sum(g*g for g in gaps); v=7; k=3
    reported=sumsq/v
    strict_all=sum(g*(g-1) for g in gaps)/v
    strict_nonmark=sum(g*(g-1) for g in gaps)/(v-k)
    print(f'mean-statistic control q=2: sum(g^2)/v={reported}, strict all-address={strict_all}, strict nonmark={strict_nonmark}')
    assert reported==3 and strict_all==2 and strict_nonmark==3.5
    # q=4 exclusion identity is also a real planar-set control, not only q=2.
    exclusion_identity(21,{3,6,7,12,14})
    print('odd-count formula for all odd A,B <= 31 and q=4 exclusion identity: PASS')


def main():
    print('== independent exclusion and arc identities ==')
    for v,D in [(7,{1,2,4}),(21,{3,6,7,12,14})]:
        assert planar(v,D) and arc_identity(v,D)
        exclusion_identity(v,D)
        print(f'v={v}: planar, all arc sums, all R/W addresses PASS')
    singer_odd_address_checks()

    print('== unpruned all-planar multiplier-orbit census ==')
    expected={ (8,2):(8,8,18), (16,2):(44,12,44),
               (27,3):(95284,84,67), (32,2):(4830,60,76) }
    for (q,p),want in expected.items():
        candidates,good,floor=census(q,p)
        got=(candidates,len(good),floor)
        assert got==want,((q,p),got,want)
        print(f'q={q},p={p}: candidates={candidates}, planar={len(good)}, exact_floor={floor}; arc identity on every planar set PASS')

    print('== direct exhaustive rank+halving inventories, k=17 ==')
    for M,want in [(26,252),(27,267),(28,275)]:
        value,witness=exhaustive_rank_inventory(17,M)
        assert value==want
        print(f'k=17,M={M}: exact maximum={value}, witness={witness}')

    print('== independent labelled-cover checks ==')
    path=Path('fixtures/labelled_witnesses.json')
    records=json.loads(path.read_text())
    assert len(records)==22
    for r in records:
        labels=labels_of_runs(r['runs'],r['L'])
        rebuilt=[];marks=[]
        for run in r['runs']:
            runmarks=[0]
            for g in run:runmarks.append(runmarks[-1]+g)
            marks += runmarks if not marks else runmarks[1:]
        assert marks==r['marks']
        if r['label'].endswith('_POS'): assert labels==list(range(1,r['L']+1))
        else: assert labels!=list(range(1,r['L']+1))
    print('all 11 positive witnesses and 11 one-step negative EXAMPLES PASS (not exclusion proofs)')
    for L,H,want in [(1,1,1),(3,2,2),(6,3,2),(7,3,0),(9,4,4),(10,4,0),(13,5,4),(14,5,0)]:
        w=brute_single_run(L,H)
        assert len(w)==want,(L,H,len(w),want)
        print(f'unpruned gap-product enumeration L={L},H={H}: covers={len(w)}')
    print('== exact integer addressed-counting inequalities ==')
    for W,want in [(61,5),(90,6),(184,7)]:
        s=next(s for s in range(1,1000) if s*s*(s+1)>=2*W)
        assert s==want and (s-1)*(s-1)*s<2*W<=s*s*(s+1)
        print(f'SOURCE counting condition forces integer c(W)>={s}: '
              f'{(s-1)*(s-1)*s}<2*{W}<={s*s*(s+1)}')
    for s in range(1,1000):
        assert (3*s+1)**3==27*s*s*(s+1)+9*s+1>=27*s*s*(s+1)
    print('cubic-sharpener PASS for every integer 1<=s<1000: '
          '(s+1/3)^3 >= s^2(s+1) >= 2|W|')
    print('q=64 row: 7 is justified by the displayed condition; its claimed 8 is NOT implied. '
          'This is a proof-gap check, not a counterexample to a possible c(W)>=8.')
    print('ALL IMPLEMENTED INDEPENDENT CHECKS PASS')


if __name__=='__main__':main()
