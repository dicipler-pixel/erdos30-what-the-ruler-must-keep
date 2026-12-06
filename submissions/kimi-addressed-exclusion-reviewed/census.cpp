// SCRIPT: census.cpp
// Exhaustive census of *all* cyclic planar difference sets of order q, up to translation.
//
// Universe: for a prime p | q, Hall's multiplier theorem gives pD = D + b, so every planar set
// has a translate that is invariant under multiplication by p.  Such a set is a union of
// <p>-orbits of Z/V (V = q^2+q+1), and it must contain exactly k = q+1 elements.
// The DFS below enumerates every union of <p>-orbits of total size k, pruning as soon as two
// marks share a folded distance min(|x-y|, V-|x-y|).  Since a planar set has exactly
// k(k-1)/2 = (V-1)/2 unordered pairs and all folded distances distinct, and the folded
// distances 1..(V-1)/2 number (V-1)/2, the surviving leaves are exactly the planar p-invariant
// sets.  Purists' check: the version with the planarity test switched on recomputes all
// k(k-1) directed differences for every survivor (asserted below).
//
// usage: ./census q p [timeLimitSeconds]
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

static u32 V, k, P;
static vector<vector<u32>> ORB;
static vector<char> SEEN;
static vector<u32> bag;
static long long leaves = 0, nodes = 0, unions = 0;
static u32 bestG = 0xffffffff; static vector<u32> bestSet;
static vector<char> inbag;

static u32 foldgap(u32 x, u32 y) { u32 d = x > y ? x - y : y - x; return min(d, V - d); }

// insert a batch of new marks, aborting (and undoing) on a repeated folded distance
static bool insertOrb(const vector<u32> &B, vector<u32> &undo) {
    for (size_t i = 0; i < B.size(); i++) {
        u32 x = B[i];
        for (size_t j = 0; j < bag.size(); j++) {
            u32 d = foldgap(x, bag[j]);
            if (SEEN[d]) { for (u32 t : undo) SEEN[t] = 0; return false; }
            SEEN[d] = 1; undo.push_back(d);
        }
        for (size_t j = 0; j < i; j++) {
            u32 d = foldgap(x, B[j]);
            if (SEEN[d]) { for (u32 t : undo) SEEN[t] = 0; return false; }
            SEEN[d] = 1; undo.push_back(d);
        }
    }
    return true;
}

static u32 maxGapOf(const vector<u32> &S) {
    vector<u32> a = S; sort(a.begin(), a.end());
    u32 g = 0;
    for (u32 i = 1; i < a.size(); i++) g = max(g, a[i] - a[i - 1]);
    g = max(g, a[0] + V - a.back());
    return g;
}

static void dfs(size_t from, u32 size) {
    nodes++;
    if (size == k) {
        leaves++;
        vector<u32> S = bag; sort(S.begin(), S.end());
        // planarity: recompute all directed differences with a bitmap (independent of the DFS pruner)
        static vector<char> mark;
        if ((u32)mark.size() < V) mark.assign(V, 0);
        for (u32 x : S) for (u32 y : S) if (x != y) { u32 d = (x + V - y) % V; assert(!mark[d]); mark[d] = 1; }
        for (u32 x : S) for (u32 y : S) if (x != y) mark[(x + V - y) % V] = 0;
        u32 g = maxGapOf(S);
        if (g < bestG) { bestG = g; bestSet = S; }
        return;
    }
    for (size_t i = from; i < ORB.size(); i++) {
        const vector<u32> &B = ORB[i];
        if (B.size() + size > k) continue;
        vector<u32> undo;
        if (!insertOrb(B, undo)) continue;
        for (u32 x : B) bag.push_back(x);
        dfs(i + 1, size + (u32)B.size());
        for (u32 x : B) bag.pop_back();
        for (u32 t : undo) SEEN[t] = 0;
    }
}

static void countOnly(size_t from, u32 size) {   // number of all orbit-unions of size k
    if (size == k) { unions++; return; }
    for (size_t i = from; i < ORB.size(); i++) {
        u32 s = ORB[i].size();
        if (s + size > k) continue;
        countOnly(i + 1, size + s);
    }
}

int main(int argc, char **argv) {
    u32 q = atoi(argv[1]); P = atoi(argv[2]);
    double tlim = argc > 3 ? atof(argv[3]) : 0;
    V = q * q + q + 1; k = q + 1;
    // orbits of Z/V under multiplication by P
    vector<char> hit(V, 0);
    for (u32 x = 0; x < V; x++) if (!hit[x]) {
        vector<u32> o; u32 y = x;
        while (!hit[y]) { hit[y] = 1; o.push_back(y); y = (u32)((u64)P * y % V); }
        ORB.push_back(o);
    }
    sort(ORB.begin(), ORB.end(), [](const vector<u32> &a, const vector<u32> &b) { return a.size() > b.size(); });
    size_t nbig = 0; for (auto &o : ORB) if (o.size() >= 8) nbig++;
    printf("# q %u p %u V %u k %u orbits %zu (size>=8: %zu) largest %zu\n", q, P, V, k, ORB.size(), nbig, ORB[0].size());
    SEEN.assign(V, 0);
    countOnly(0, 0);
    printf("orbit unions of size k: %lld\n", unions);
    dfs(0, 0);
    printf("planar p-invariant sets: %lld\n", leaves);
    printf("exact floor (min over all planar sets of the largest gap): %u\n", bestG);
    printf("witness dial:"); for (u32 x : bestSet) printf(" %u", x); printf("\n");
    return 0;
}
