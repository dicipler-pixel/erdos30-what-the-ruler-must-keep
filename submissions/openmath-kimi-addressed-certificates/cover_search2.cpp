// SCRIPT: cover_search2.cpp -- exhaustive indexed-subset certificate decisions.
// cover_search2.cpp  (m4, swarm smxcl5vo0, direction d2)
// Second, faster enumeration of all s-subsets in increasing index order, with coverage carried
// incrementally along the path (contributions of the newly adjoined mark only, so no undo is
// needed: each node owns its copy).  Same sound prune as cover_search.cpp.
// Usage: ./cover_search2 data.txt s [NOPRUNE]
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <cstdint>
#include <vector>
using namespace std;
typedef unsigned long long u64;
typedef unsigned __int128 u128;

static int V, K, L;
static vector<int> D, W, Wpos;
static vector<vector<u128>> TRIP;
static int WORDS;
static vector<u64> FULLMASK;
static bool NOPRUNE = false;
static long long nodes = 0, leaves = 0;
static vector<int> path, solution;

static void build_triples() {
    TRIP.assign(L, {});
    for (int x = 0; x < L; x++) {
        int t = W[x];
        for (int bi = 0; bi < K; bi++) for (int ci = 0; ci < K; ci++) {
            int need = ((D[bi] + D[ci] - t) % V + V) % V;
            int lo = 0, hi = K - 1, di = -1;
            while (lo <= hi) { int mid = (lo + hi) / 2;
                if (D[mid] == need) { di = mid; break; }
                if (D[mid] < need) lo = mid + 1; else hi = mid - 1; }
            if (di >= 0) TRIP[x].push_back(((u128)1 << bi) | ((u128)1 << ci) | ((u128)1 << di));
        }
    }
}

// contributions of the triples that contain the new mark (index e), all other marks in path
static void add_contrib(int e, const vector<u64>& covin, vector<u64>& covout) {
    covout = covin;
    int vals[200], n = 0;
    for (int j : path) { vals[n++] = D[j]; }
    vals[n++] = D[e];
    for (int a = 0; a < n; a++) for (int b = 0; b < n; b++) {
        int x1 = ((vals[a] + vals[b] - D[e]) % V + V) % V;      // e as d
        int x2 = ((D[e] + vals[a] - vals[b]) % V + V) % V;      // e as b or c
        int p1 = Wpos[x1]; if (p1 >= 0) covout[p1 >> 6] |= 1ULL << (p1 & 63);
        int p2 = Wpos[x2]; if (p2 >= 0) covout[p2 >> 6] |= 1ULL << (p2 & 63);
    }
}

static bool feasible(int start, const vector<u64>& cov) {
    if (NOPRUNE) return true;
    u128 inS = 0, forbidden = 0;
    for (int i : path) inS |= (u128)1 << i;
    for (int i = 0; i < start; i++) if (!((inS >> i) & 1)) forbidden |= (u128)1 << i;
    if (forbidden == 0) return true;
    for (int p = 0; p < L; p++) {
        if ((cov[p >> 6] >> (p & 63)) & 1) continue;
        bool ok = false;
        for (u128 m : TRIP[p]) if ((m & forbidden) == 0) { ok = true; break; }
        if (!ok) return false;
    }
    return true;
}

static bool dfs(int s, int start, const vector<u64>& cov) {
    nodes++;
    int need = s - (int)path.size();
    if (need == 0) { leaves++; if (cov == FULLMASK) { solution = path; return true; } return false; }
    if (!feasible(start, cov)) return false;
    for (int i = start; i <= K - need; i++) {
        path.push_back(i);
        vector<u64> c2;
        add_contrib(i, cov, c2);
        bool ok = dfs(s, i + 1, c2);
        if (ok) return true;
        path.pop_back();
    }
    return false;
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "usage: %s data.txt s [NOPRUNE]\n", argv[0]); return 2; }
    if (argc > 3 && string(argv[3]) == "NOPRUNE") NOPRUNE = true;
    FILE* f = fopen(argv[1], "r");
    int g, st;
    if (!f || fscanf(f, "%d %d %d %d %d", &V, &K, &L, &g, &st) != 5) return 1;
    D.resize(K); W.resize(L);
    for (int i = 0; i < K; i++) if (fscanf(f, "%d", &D[i]) != 1) return 1;
    for (int i = 0; i < L; i++) if (fscanf(f, "%d", &W[i]) != 1) return 1;
    fclose(f);
    int s = atoi(argv[2]);
    WORDS = (L + 63) / 64;
    Wpos.assign(V, -1);
    for (int i = 0; i < L; i++) Wpos[W[i]] = i;
    FULLMASK.assign(WORDS, ~0ULL);
    if (L % 64) FULLMASK[WORDS - 1] = (1ULL << (L % 64)) - 1;
    build_triples();
    long long bad = 0;
    for (int x = 0; x < L; x++) if ((long long)TRIP[x].size() != K) bad++;
    if (bad) { fprintf(stderr, "ABORT triple table\n"); return 3; }
    vector<u64> cov0(WORDS, 0);
    bool ok = dfs(s, 0, cov0);
    if (ok) { printf("FOUND %d", (int)solution.size()); for (int i : solution) printf(" %d", D[i]); printf("\n"); }
    else printf("NONE\n");
    fprintf(stderr, "nodes=%lld leaves=%lld\n", nodes, leaves);
    return 0;
}
