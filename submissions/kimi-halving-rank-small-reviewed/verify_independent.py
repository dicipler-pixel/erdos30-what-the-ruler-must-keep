# SCRIPT: verify_independent.py
"""Independent sparse-DP and exhaustive small-case checks of the rank+halving relaxation."""
from collections import defaultdict


def ranks(M):
    return [(j, 1 + j * (j - 1) // 2) for j in range(1, M + 1)
            if 1 + j * (j - 1) // 2 <= M]


def sparse_max(k, M):
    """Separate exact sparse dynamic program; no solver or floating point."""
    R = ranks(M)
    dp = {0: {tuple(j for j, T in R): 0}}
    for u in range(1, M + 1, 2):
        nxt = defaultdict(dict)
        s = 0
        while s == 0 or (1 << (s - 1)) * u <= M:
            val = u * ((1 << s) - 1)
            for cost, dct in dp.items():
                for defs, v in dct.items():
                    ns = tuple(min(s, (T // u).bit_length()) if u <= T else 0
                               for j, T in R)
                    nd = tuple(max(0, a - b) for a, b in zip(defs, ns))
                    nc = cost + s
                    if nc <= k and val + v > nxt[nc].get(nd, -1):
                        nxt[nc][nd] = v + val
            s += 1
        dp = nxt
    return dp[k][(0,) * len(R)]


def exhaustive(k, M):
    """Enumerate every legal chain prefix; return maximum and a raw gap multiset."""
    channels = []
    for u in range(1, M + 1, 2):
        top = 0
        while (1 << top) * u <= M:
            top += 1
        channels.append((u, top))
    R = ranks(M)
    best = -1
    witness = None

    def visit(i, cost, value, chosen):
        nonlocal best, witness
        if cost > k:
            return
        if i == len(channels):
            if cost != k:
                return
            ordered = sorted(chosen)
            if any(len([g for g in ordered if g <= T]) < j for j, T in R):
                return
            if value > best:
                best, witness = value, ordered
            return
        u, top = channels[i]
        for s in range(top + 1):
            visit(i + 1, cost + s, value + u * ((1 << s) - 1),
                  chosen + [u * (1 << t) for t in range(s)])

    visit(0, 0, 0, [])
    return best, witness


def check_witness(gaps, k, M):
    assert len(gaps) == k == len(set(gaps))
    assert all(g > 0 and g <= M for g in gaps)
    for g in gaps:
        assert g % 2 == 1 or g // 2 in gaps
    for j, T in ranks(M):
        assert sum(g <= T for g in gaps) >= j
    return sum(gaps)


if __name__ == '__main__':
    print('# Separate exact sparse DP, without the optimized C++ implementation')
    for k, M in [(17, 26), (17, 27), (17, 28), (33, 53), (33, 54)]:
        value = sparse_max(k, M)
        print(f'k={k} M={M} independent_max={value} target={k*k-k+1} '
              f'target_feasible={value >= k*k-k+1}')
    print('# Exhaustive enumeration of every prefix at k=17, including the M=27 negative control')
    for M, expected in [(26, 252), (27, 267), (28, 275)]:
        value, witness = exhaustive(17, M)
        assert value == expected
        assert check_witness(witness, 17, M) == expected
        print(f'k=17 M={M} exhaustive_max={value} raw_gaps={witness}')
    print('PASS: independent maxima, all-prefix enumeration, raw witnesses and negative control')
