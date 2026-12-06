# SCRIPT: replay.py
"""Exact verifier for short-label ranks plus halving closure."""
STAIRCASE = (1, 2, 4, 7, 10, 14, 19, 22, 29, 38, 46, 48)
CASES = (
 (129,210,3,287,[(1,1,6),(3,4,12),(4,7,6),(5,10,51),(7,19,6),(8,22,180),(10,38,23)],
 "7ffff7f7fff7777777777555545ff77f55555001f5c000320154b"),
 (257,417,4,737,[(1,1,8),(3,4,16),(4,7,8),(5,10,40),(8,22,76),(10,38,337),(11,46,120),(12,48,128)],
 "3ffff7f7f7fff7fff7f7f7f7f7f77777777777777777555545555ff777f7f777775555555540001f577554000000c502002141147"),
 (513,828,2,711,[(1,1,2),(2,2,6),(3,4,6),(5,10,10),(6,14,12),(7,19,4),(8,22,34),(10,38,16),(11,46,2),(12,48,224),(13,79,279),(14,92,114)],
 "1fffffff7fff7fffffff7f7fff7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7777777777777777777777777777777775555555555555557fff7f7fff77f7777777777777775555555555555555400000007f77f5d555555500000000000075c80000000004a00000d40927"),
)

def rank(j):
    return STAIRCASE[j-1] if j <= len(STAIRCASE) else 1+j*(j-1)//2

def chain_max(root, cap, weight):
    best = run = 0
    while root <= cap:
        run += weight(root)
        best = max(best, run)
        root *= 2
    return best

def upper(k, cap, scale, u, rows, rank_bound=rank):
    assert scale > 0 and len({j for j, _, _ in rows}) == len(rows)
    assert all(1 <= j <= k and t == rank_bound(j) and w > 0 for j,t,w in rows)
    def weight(g):
        return scale*g-u+sum(w for j,t,w in rows if g <= t)
    return u*k-sum(j*w for j,t,w in rows)+sum(
        chain_max(r,cap,weight) for r in range(1,cap+1,2))

def witness_ok(w, k, cap):
    return (len(w)==k and w==sorted(set(w)) and w[0]>0 and w[-1]<=cap
            and all(g%2 or g//2 in w for g in w)
            and all(g<=rank(j) for j,g in enumerate(w,1)))

def main():
    for k,cap,d,u,rows,h in CASES:
        q=k-1; target=k*q+1
        s=upper(k,cap,d,u,rows)
        assert s<d*target,(k,s,d*target)
        mask=int(h,16)
        w=[i+1 for i in range(mask.bit_length()) if (mask>>i)&1]
        assert witness_ok(w,k,cap+1)
        assert not witness_ok(w,k,cap)
        # Preserve cardinality and cap; explicitly remove the required half of 2.
        replacement=next(g for g in range(1,cap+2,2) if g not in w)
        tampered=sorted(w[1:]+[replacement])
        assert len(tampered)==k and 1 not in tampered and 2 in tampered
        assert not witness_ok(tampered,k,cap+1)
        if q in (128,256):
            assert sum(w)==target
            kind="exact-sum"
        else:
            assert sum(w)>target and cap+1==829
            kind="threshold only"
            triangular=lambda j: 1+j*(j-1)//2
            rows0=[(1,1,8),(3,4,16),(4,7,20),(5,11,12),(6,16,24),
                   (7,22,72),(9,37,24),(10,46,264),(12,67,21),(13,79,720),(14,92,240)]
            s0=upper(k,cap,4,1425,rows0,triangular)
            assert s0<4*target
            print(f"q=512 control: triangular cap 828 rejected ({s0} < {4*target} at scale 4)")
        print(f"q={q}: cap {cap} rejected ({s} < {d*target} at scale {d})")
        print(f"  cap {cap+1}: {len(w)} entries, sum {sum(w)}, target {target} ({kind})")
        print("  controls: lower-cap readback and missing-half witness rejected")

if __name__ == "__main__":
    main()
