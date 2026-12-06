# SCRIPT: all_planar_orbit.py
"""Zero-address question over the DILATION ORBIT of every planar difference set.

For each centered (doubling-invariant) planar difference set E in Z_v at small q,
take the full unit-dilation orbit {uE : u in Z_v^*} and ask, exactly:

    max over u of (largest gap of uE)   ==?   max over u of (gap of uE through 0)

This is the paper's zero-address question with the Singer family replaced by an
arbitrary planar set.  Both quantities are invariant under u -> -u and u -> 2u,
so only the classes mod <-1,2> are visited.
"""
import sys
from collections import Counter
from all_planar import enumerate_sets, cycles


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def dial_classes(v):
    seen, reps = set(), []
    units = [u for u in range(1, v) if gcd(u, v) == 1]
    for u in units:
        if u in seen:
            continue
        reps.append(u)
        x = u
        while x not in seen:
            seen.add(x)
            x = (2 * x) % v
            seen.add(x)
            x = (v - x) % v
    return reps


def orbit_test(E, v):
    reps = dial_classes(v)
    Gmax, L0max, Gu, L0u = 0, 0, None, None
    for u in reps:
        m = sorted((u * x) % v for x in E)
        k = len(m)
        G, L0 = 0, 0
        for i in range(k):
            s = m[i]
            L = (m[(i + 1) % k] - s) % v or v
            if L > G:
                G = L
            if s + L > v:          # interior contains address 0
                L0 = L
        if G > Gmax:
            Gmax, Gu = G, u
        if L0 > L0max:
            L0max, L0u = L0, u
    return Gmax, L0max, Gu, L0u, len(reps)


if __name__ == "__main__":
    for q in [int(a) for a in sys.argv[1:]] or [16, 32]:
        v, k, found, lens = enumerate_sets(q)
        cls = len(dial_classes(v))
        wins = 0
        fails = []
        for idx, E in enumerate(found):
            G, L0, Gu, L0u, nc = orbit_test(E, v)
            if G == L0:
                wins += 1
            else:
                fails.append((G, L0, E))
        print(f"q={q} v={v} centered planar sets={len(found)} dial classes per orbit={cls}")
        print(f"  orbits where max_u G(uE) == max_u L0(uE): {wins}/{len(found)}")
        print(f"  failures (G_max, L0_max, set): {[(f[0], f[1]) for f in fails][:10]}")
        if fails:
            f = fails[0]
            print(f"  smallest failing set: {list(f[2])}")
