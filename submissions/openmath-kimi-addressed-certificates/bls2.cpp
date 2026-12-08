// SCRIPT: bls2.cpp -- branch-on-least-covered-address certificate decisions.
// bls2.cpp  (m4, swarm smxcl5vo0, direction d2)
// Faster version of the branch-on-least-covered-address decision procedure.
// Changes vs bls.cpp: the constraint heuristic scans at most SCAN uncovered addresses, and the
// candidate triples are tried in order of the number of new addresses they cover.
// Both are search-order choices only: the branching stays exhaustive.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <unordered_set>
using namespace std;
typedef unsigned long long u64;
typedef unsigned __int128 u128;
struct U128Hash { size_t operator()(u128 x) const { u64 lo=(u64)x, hi=(u64)(x>>64);
    lo ^= hi + 0x9e3779b97f4a7c15ULL + (lo<<6) + (lo>>2); return (size_t)lo; } };

static int V, K, L, BUDGET, WORDS, SCAN = 12;
static vector<int> D, W, Wpos;
static vector<vector<u128>> TRIP;
static unordered_set<u128, U128Hash> seenSet;
static long long nodes = 0, memo_hits = 0;
static vector<int> bestsol;

static inline int pc(u128 x) { return __builtin_popcountll((u64)x) + __builtin_popcountll((u64)(x >> 64)); }

static void covered_by(const vector<int>& S, vector<u64>& cov) {
    cov.assign(WORDS, 0);
    int s = (int)S.size();
    for (int a = 0; a < s; a++) for (int b = 0; b < s; b++) for (int c = 0; c < s; c++) {
        int x = ((D[S[a]] + D[S[b]] - D[S[c]]) % V + V) % V;
        int p = Wpos[x];
        if (p >= 0) cov[p >> 6] |= 1ULL << (p & 63);
    }
}

static bool full(const vector<u64>& cov) {
    for (int w = 0; w < WORDS; w++) {
        u64 want = ~0ULL;
        if (w == WORDS - 1 && (L % 64)) want = (1ULL << (L % 64)) - 1;
        if (cov[w] != want) return false;
    }
    return true;
}

static bool solve(vector<int>& S) {
    nodes++;
    vector<u64> cov;
    covered_by(S, cov);
    if (full(cov)) { bestsol = S; return true; }
    if ((int)S.size() == BUDGET) return false;
    u128 inS = 0;
    for (int i : S) inS |= (u128)1 << i;
    if (seenSet.count(inS)) { memo_hits++; return false; }
    int room = BUDGET - (int)S.size();
    int bestcnt = 1 << 30; vector<u128> bcand; int scanned = 0;
    for (int p = 0; p < L && scanned < SCAN; p++) {
        if ((cov[p >> 6] >> (p & 63)) & 1) continue;
        scanned++;
        int cnt = 0;
        vector<u128> v;
        for (u128 m : TRIP[p]) {
            int add = pc(m & ~inS);
            if (add <= room) { cnt++; v.push_back(m); }
        }
        if (cnt < bestcnt) { bestcnt = cnt; bcand = v; if (cnt == 0) break; }
    }
    if (bestcnt == 0) { if (seenSet.size() < 30000000ULL) seenSet.insert(inS); return false; }
    sort(bcand.begin(), bcand.end());
    bcand.erase(unique(bcand.begin(), bcand.end()), bcand.end());
    // order candidates by how many currently uncovered addresses they would cover
    vector<pair<int, u128>> ord;
    for (u128 m : bcand) {
        int gain = 0;
        u128 ms = m;
        for (int p = 0; p < L; p++) {
            if ((cov[p >> 6] >> (p & 63)) & 1) continue;
            for (u128 t : TRIP[p]) if ((t & ~ms) == 0) { gain++; break; }
        }
        ord.push_back({-gain, m});
    }
    sort(ord.begin(), ord.end());
    for (auto& pr : ord) {
        u128 m = pr.second;
        vector<int> S2 = S;
        for (int i = 0; i < K; i++) if ((m >> i) & 1) if (find(S2.begin(), S2.end(), i) == S2.end()) S2.push_back(i);
        sort(S2.begin(), S2.end());
        if (solve(S2)) return true;
    }
    if (seenSet.size() < 30000000ULL) seenSet.insert(inS);
    return false;
}

int main(int argc, char** argv) {
    FILE* f = fopen(argv[1], "r");
    int g, st;
    if (!f || fscanf(f, "%d %d %d %d %d", &V, &K, &L, &g, &st) != 5) return 1;
    D.resize(K); W.resize(L);
    for (int i = 0; i < K; i++) if (fscanf(f, "%d", &D[i]) != 1) return 1;
    for (int i = 0; i < L; i++) if (fscanf(f, "%d", &W[i]) != 1) return 1;
    fclose(f);
    BUDGET = atoi(argv[2]);
    if (argc > 3) SCAN = atoi(argv[3]);
    WORDS = (L + 63) / 64;
    Wpos.assign(V, -1);
    for (int i = 0; i < L; i++) Wpos[W[i]] = i;
    TRIP.assign(L, {});
    long long bad = 0;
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
        if ((long long)TRIP[x].size() != K) bad++;
    }
    if (bad) { fprintf(stderr, "ABORT triple table\n"); return 3; }
    vector<int> S;
    bool ok = solve(S);
    if (ok) { printf("FOUND %d", (int)bestsol.size()); for (int i : bestsol) printf(" %d", D[i]); printf("\n"); }
    else printf("NONE\n");
    fprintf(stderr, "nodes=%lld memo=%zu hits=%lld scan=%d\n", nodes, seenSet.size(), memo_hits, SCAN);
    return 0;
}
