# SCRIPT: inventory.py
"""Exact data model for the rank-relaxed halving inventory at order q=k-1.

Definitions (all integer):
 * a root is an odd u in [1,M]; its option of prefix length s uses values
   u,2u,...,2^(s-1)u  (s>=0; s=0 is the empty option, never a column)
 * option (u,s) legal  <=>  u*2^(s-1) <= M
 * cardinality s, score u*(2^s-1)  (= sum of the prefix values)
 * thresholds T_j = 1 + j(j-1)/2 for j=1..J(M), J(M)=max{j: T_j<=M}
 * supply of option (u,s) at threshold T:
       min(s, floor(log2(T/u))+1) if u<=T else 0
   which is exactly  #{i in [0,s-1] : u*2^i <= T}.
"""

# SCRIPT: inventory.py


def thresholds(M):
    T = []
    j = 1
    while 1 + j * (j - 1) // 2 <= M:
        T.append(1 + j * (j - 1) // 2)
        j += 1
    return T


def options(M):
    """list of dicts: u, s, card, score, counts (tuple over thresholds)"""
    T = thresholds(M)
    out = []
    u = 1
    while u <= M:
        s = 1
        while u * (1 << s) <= M:  # u*2^s <= M keeps last value u*2^(s-1) <= M/2
            s += 1
        # now s = s_max : u*2^(s-1) <= M  and  u*2^s > M
        for t in range(1, s + 1):
            counts = tuple(
                min(t, (T[j] // u).bit_length()) if u <= T[j] else 0
                for j in range(len(T))
            )
            # floor(log2(T/u))+1 == (T//u).bit_length() for T//u >= 1
            assert all(
                counts[j]
                == sum(1 for i in range(t) if u * (1 << i) <= T[j])
                for j in range(len(T))
            )
            out.append(dict(u=u, s=t, card=t, score=u * ((1 << t) - 1), counts=counts))
        u += 2
    return T, out


if __name__ == "__main__":
    for M in (28, 54, 107, 205, 208, 209, 210):
        T, opts = options(M)
        print("M=%d  J=%d  T=%s  ncols=%d" % (M, len(T), T[:5] + (["..."] if len(T) > 5 else []) + T[-2:], len(opts)))
