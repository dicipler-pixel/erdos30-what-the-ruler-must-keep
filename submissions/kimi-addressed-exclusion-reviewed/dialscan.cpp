// SCRIPT: dialscan.cpp
// Exact scan over all dilates (dials) u*D of the trace-zero Singer set D of order q=2^m.
// For every class u ~ +-2^j u (which gives the *same* dial because 2D = D, and -u reverses
// the circle so gap lengths are unchanged) one representative is scanned; class sizes are
// accumulated so tie counts are counts of units, not classes.
//
// Reported per order:
//   * planarity of D (all k(k-1) ordered differences distinct), doubling invariance, |D|=q+1
//   * minMax : min over all dials of the largest cyclic gap        (upper bound on the gap floor)
//   * argmin dial, its gap multiset
//   * maxAnch: max over all dials of the length of the gap through address 0
//   * tie counts, and the halving daughter/sister data of the winning anchored dial
//
// usage: ./dialscan m [doMaxGap]      (q = 2^m, n = 3m)
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <numeric>
#include <vector>
using namespace std;
typedef unsigned long long u64;
typedef uint32_t u32;

static int NB;          // field degree n = 3m
static u64 POLY;        // reduction polynomial, bit NB set
static vector<u64> FR;  // prime factors of 2^n-1

static inline u64 stepk(u64 a) { a <<= 1; if ((a >> NB) & 1) a ^= POLY; return a; }
static u64 mulslow(u64 a, u64 b) { u64 c = 0; for (int i = 0; i < NB; i++) { if ((b >> i) & 1) c ^= a; a = stepk(a); } return c; }
static u64 powf(u64 a, u64 e) { u64 r = 1; while (e) { if (e & 1) r = mulslow(r, a); a = mulslow(a, a); e >>= 1; } return r; }
static vector<u64> pf(u64 n) { vector<u64> f; for (u64 d = 2; d * d <= n; d++) if (n % d == 0) { f.push_back(d); while (n % d == 0) n /= d; } if (n > 1) f.push_back(n); return f; }
static bool xprimitive(u64 poly) {
    u64 saveP = POLY; int saveN = NB; POLY = poly; NB = 64 - __builtin_clzll(poly) - 1;
    u64 ord = (1ULL << NB) - 1; vector<u64> f = pf(ord); bool ok = powf(2, ord) == 1;
    for (u64 p : f) if (ok && powf(2, ord / p) == 1) ok = false;
    POLY = saveP; NB = saveN; return ok;
}
static u64 findprim(int n) {           // fewest terms first, then smallest
    vector<u64> cands;
    for (int r = 1; r <= 3 && r < n; r++) {
        vector<int> idx(r); iota(idx.begin(), idx.end(), 1);
        while (true) {
            u64 p = (1ULL << n) | 1;
            for (int i : idx) p |= 1ULL << i;
            cands.push_back(p);
            int k = r - 1;
            while (k >= 0 && idx[k] == n - r + k) k--;
            if (k < 0) break;
            idx[k]++; for (int j = k + 1; j < r; j++) idx[j] = idx[j - 1] + 1;
        }
    }
    sort(cands.begin(), cands.end());
    for (u64 p : cands) if (xprimitive(p)) return p;
    fprintf(stderr, "no primitive poly for n=%d\n", n); exit(1);
}

int main(int argc, char **argv) {
    int m = atoi(argv[1]);
    bool doMaxGap = (argc > 2 ? atoi(argv[2]) : 1);
    int q = 1 << m;
    NB = 3 * m;
    POLY = findprim(NB);
    u32 V = (u32)q * (u32)q + (u32)q + 1;
    u32 k = q + 1;
    printf("# q %d  n %d  poly 0x%llx  V %u  k %u\n", q, NB, (unsigned long long)POLY, V, k);
    fflush(stdout);

    // --- trace-zero Singer set of exponents -------------------------------------------
    vector<u64> tabA[6], tabB[6], tabC[6];
    u64 stq = powf(2, (u64)q), stz = powf(2, (u64)q * (u64)q);
    for (int ch = 0; ch < 6; ch++) for (int v = 0; v < 256; v++) {
        u64 b = (u64)v << (8 * ch);
        tabA[ch].push_back(b);              // identity multiplier: used for nothing but symmetry
        tabB[ch].push_back(mulslow(stq, b));
        tabC[ch].push_back(mulslow(stz, b));
    }
    auto mulT = [&](const vector<u64> *T, u64 x) {
        u64 y = 0; for (int ch = 0; ch < 6; ch++) y ^= T[ch][(x >> (8 * ch)) & 255]; return y;
    };
    vector<u32> D;
    u64 a = 1, b = 1, c = 1;
    for (u32 j = 0; j < V; j++) {
        if ((a ^ b ^ c) == 0) D.push_back(j);
        a = stepk(a); b = mulT(tabB, b); c = mulT(tabC, c);
    }
    if ((int)D.size() != k) { printf("# FAIL |D|=%zu\n", D.size()); return 1; }
    if (D[0] == 0) { printf("# FAIL 0 in D\n"); return 1; }
    {   // planarity + doubling
        vector<u32> mark(V / 8 + 1, 0);
        int bad = 0;
        for (u32 x : D) for (u32 y : D) if (x != y) { u32 d = (x + V - y) % V; if (mark[d >> 5] >> (d & 31) & 1) bad++; mark[d >> 5] |= 1u << (d & 31); }
        int dub = 1; vector<char> inD(V, 0); for (u32 x : D) inD[x] = 1;
        for (u32 x : D) if (!inD[(2 * (u64)x) % V]) dub = 0;
        printf("# planar %d  doubling %d  distinct_differences %d\n", bad == 0, dub, (int)D.size() * (int)(D.size() - 1) == (int)V - 1);
        fflush(stdout);
    }

    // --- scan all dials ----------------------------------------------------------------
    vector<char> seen(V, 0);
    long long reps = 0, units = 0;
    u32 minMax = V; u32 minMaxU = 0; long long minMaxTies = 0;
    u32 maxAnch = 0; u32 maxAnchU = 0; long long maxAnchTies = 0;
    vector<u32> res(k), bestGaps;
    for (u32 u = 1; u < V; u++) {
        if (seen[u]) continue;
        if (std::__gcd(u, V) != 1u) { seen[u] = 1; continue; }
        long long sz = 0; u32 w = u;
        do { if (!seen[w]) { seen[w] = 1; sz++; }
             if (!seen[V - w]) { seen[V - w] = 1; sz++; }
             w = (u32)((2 * (u64)w) % V); } while (w != u);
        reps++; units += sz;
        // residues
        u32 mn = V, mx = 0;
        for (u32 i = 0; i < k; i++) { u32 x = (u32)(((u64)u * D[i]) % V); res[i] = x; if (x < mn) mn = x; if (x > mx) mx = x; }
        u32 anch = mn + V - mx;
        if (anch > maxAnch) { maxAnch = anch; maxAnchU = u; maxAnchTies = sz; }
        else if (anch == maxAnch) maxAnchTies += sz;
        if (doMaxGap) {
            sort(res.begin(), res.end());
            u32 g = 0;
            for (u32 i = 1; i < k; i++) { u32 d = res[i] - res[i - 1]; if (d > g) g = d; }
            u32 d0 = res[0] + V - res[k - 1]; if (d0 > g) g = d0;
            if (g < minMax) { minMax = g; minMaxU = u; minMaxTies = sz; }
            else if (g == minMax) minMaxTies += sz;
        }
        if (reps % 200000 == 0) { printf("# progress reps %lld units %lld\n", reps, units); fflush(stdout); }
    }
    long long unitsinring = 0; for (u32 u = 1; u < V; u++) if (std::__gcd(u, V) == 1u) unitsinring++;
    printf("q %d V %u k %u classes %lld units %lld  (units in Z/V: %lld)\n", q, V, k, reps, units, unitsinring);
    printf("maxAnch %u unit %u ties %lld\n", maxAnch, maxAnchU, maxAnchTies);
    if (doMaxGap) {
        printf("minMax %u unit %u ties %lld\n", minMax, minMaxU, minMaxTies);
        // gap multiset of the minimising dial, and its halving daughter / sister
        vector<u32> d;
        for (u32 i = 0; i < k; i++) d.push_back((u32)(((u64)minMaxU * D[i]) % V));
        sort(d.begin(), d.end());
        vector<u32> gaps; for (u32 i = 1; i < k; i++) gaps.push_back(d[i] - d[i - 1]);
        gaps.push_back(d[0] + V - d[k - 1]);
        sort(gaps.begin(), gaps.end());
        printf("argmin_gaps");
        for (u32 g : gaps) printf(" %u", g);
        printf("\n");
        printf("argmin_check_max %u sum %llu distinct %d\n", gaps.back(), (unsigned long long)accumulate(gaps.begin(), gaps.end(), 0ULL), (int)(unique(gaps.begin(), gaps.end()) - gaps.begin()) == (int)gaps.size());
    }
    // halving structure of the winning anchored dial
    {
        vector<u32> d; vector<char> inD(V, 0);
        for (u32 i = 0; i < k; i++) d.push_back((u32)(((u64)maxAnchU * D[i]) % V));
        for (u32 x : d) inD[x] = 1;
        sort(d.begin(), d.end());
        u32 lo = d.back(), hi = d[0];       // gap through 0 : (lo, hi) going up through 0
        printf("anch_gap_through0 left_end %d right_end %u length %u\n", (int)lo - (int)V, hi, hi + V - lo);
        u32 L = hi + V - lo;
        u64 inv2 = (u64)(V + 1) / 2;
        for (int it = 0; it < 40 && L % 2 == 0; it++) {
            u32 L2 = L / 2;
            u32 a2 = (u32)(((u64)((u32)(lo)) * inv2) % V);   // lo/2 mod V  (lo is the mark below 0)
            u32 b2 = (u32)(((u64)(hi) * inv2) % V);
            printf("  halve step %d: candidates %u %u inD %d %d", it, a2, b2, (int)inD[a2], (int)inD[b2]);
            // the two preimages of the arc [lo,hi]; one of them contains 0
            u32 x1 = a2, y1 = (u32)((a2 + L2) % V);
            u32 x2 = (u32)((a2 + V / 2 + 1) % V);
            u32 lo2 = x1, hi2 = y1;
            if (!(lo2 > hi2)) { printf(" -> arc %d..%u len %u\n", (int)lo2 - (int)V, hi2, L2); }
            else printf(" -> (wrapped)\n");
            lo = lo2; hi = hi2; L = L2;
        }
        if (L % 2 == 1) printf("  halving chain stops: length %u is odd\n", L);
    }
    return 0;
}
