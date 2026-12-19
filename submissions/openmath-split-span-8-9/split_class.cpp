// SCRIPT: SPLIT_CLASS_01
//
// Every homometry class that splits, at one (k, D).
//
// A mark set is k integers 0 = A[0] < ... < A[k-1] = D. It is a genuine ruler when
// its C(k,2) positive differences are all distinct. Two sets are homometric when
// they share a difference multiset; a class SPLITS when two of its members carry
// different m*, where m* is the least level at which no genuine ruler matches the
// set's index-pair record at every level up to that one.
//
// m* is computed from the closed form
//     m*(A) = max over genuine rulers B of  min over pairs p with g_A(p) != g_B(p)
//                                             of min(g_A(p), g_B(p)),
// infinite when A is itself a ruler. That is the largest first-differing level.
//
// Build:  g++ -O3 -std=c++17 split_class.cpp -o split_class
// Run:    ./split_class <k> <D>
//
// Exhaustive over every mark set with both endpoints fixed. Storage is one byte per
// entry, so k = 9 at span 45 (38 million sets) fits in memory.

#include <bits/stdc++.h>
using namespace std;

int K, D, NP;
vector<vector<uint8_t>> rulers;

static inline void gapsOf(const uint8_t* m, uint8_t* g){
    int p = 0;
    for (int i = 0; i < K; i++) for (int j = i+1; j < K; j++) g[p++] = (uint8_t)(m[j]-m[i]);
}

bool isRuler(const uint8_t* g){
    static uint8_t tmp[210];
    for (int i = 0; i < NP; i++) tmp[i] = g[i];
    sort(tmp, tmp+NP);
    for (int i = 1; i < NP; i++) if (tmp[i] == tmp[i-1]) return false;
    return true;
}

int mstar(const uint8_t* g){
    // No genuine ruler at this (k,D): no ruler agrees with any record at any level,
    // so the lane's convention gives m* = 1 for every set. The empty loop below would
    // otherwise return 0, which is not a level. Both conventions agree on every set
    // when the pool is nonempty, and no census run here has an empty pool, so this
    // line changes no printed number; it keeps the code with the definition.
    if (rulers.empty()) return 1;
    int best = 0;
    for (const auto& B : rulers){
        int lam = INT_MAX;
        for (int p = 0; p < NP; p++){
            if (g[p] != B[p]){
                int lo = min((int)g[p], (int)B[p]);
                if (lo < lam) lam = lo;
                if (lam <= best) break;
            }
        }
        if (lam == INT_MAX) return INT_MAX;
        if (lam > best) best = lam;
    }
    return best;
}

uint64_t hashSorted(const uint8_t* g){
    static uint8_t tmp[210];
    for (int i = 0; i < NP; i++) tmp[i] = g[i];
    sort(tmp, tmp+NP);
    uint64_t h = 1469598103934665603ULL;
    for (int i = 0; i < NP; i++){ h ^= (uint64_t)tmp[i]; h *= 1099511628211ULL; }
    return h;
}

int main(int argc, char** argv){
    K = atoi(argv[1]); D = atoi(argv[2]);
    NP = K*(K-1)/2;

    // ---- enumerate, storing marks and gaps compactly
    vector<uint8_t> marks, gaps;
    vector<int> mid(K-2);
    function<void(int,int)> rec = [&](int pos, int start){
        if (pos == K-1){
            vector<uint8_t> m(K); m[0]=0;
            for (int i=1;i<K-1;i++) m[i]=(uint8_t)mid[i-1];
            m[K-1]=(uint8_t)D;
            uint8_t g[210]; gapsOf(m.data(), g);
            if (isRuler(g)) rulers.push_back(vector<uint8_t>(g, g+NP));
            marks.insert(marks.end(), m.begin(), m.end());
            gaps.insert(gaps.end(), g, g+NP);
            return;
        }
        for (int v = start; v <= D-(K-1-pos); v++){ mid[pos-1]=v; rec(pos+1, v+1); }
    };
    mid.assign(K-2, 0); rec(1,1);
    size_t n = marks.size()/K;
    fprintf(stderr, "k=%d D=%d sets=%zu rulers=%zu\n", K, D, n, rulers.size());

    // ---- hash, then sort indices by hash
    vector<uint64_t> H(n);
    for (size_t i=0;i<n;i++) H[i] = hashSorted(&gaps[i*NP]);
    vector<uint32_t> idx(n); iota(idx.begin(), idx.end(), 0);
    sort(idx.begin(), idx.end(), [&](uint32_t a, uint32_t b){ return H[a] < H[b]; });

    long long multi = 0, splits = 0;
    size_t i = 0;
    vector<uint8_t> key;
    map<vector<uint8_t>, vector<uint32_t>> exact;
    while (i < n){
        size_t j = i;
        while (j < n && H[idx[j]] == H[idx[i]]) j++;
        if (j - i > 1){
            exact.clear();
            for (size_t t=i;t<j;t++){
                key.assign(gaps.begin()+ (size_t)idx[t]*NP, gaps.begin()+ (size_t)idx[t]*NP + NP);
                sort(key.begin(), key.end());
                exact[key].push_back(idx[t]);
            }
            for (auto& kv : exact){
                if (kv.second.size() < 2) continue;
                multi++;
                set<int> vals;
                for (uint32_t id : kv.second) vals.insert(mstar(&gaps[(size_t)id*NP]));
                if (vals.size() > 1){
                    splits++;
                    printf("SPLIT k=%d D=%d size=%zu values:", K, D, kv.second.size());
                    for (int v : vals) printf(" %d", v);
                    printf("\n");
                    for (uint32_t id : kv.second){
                        printf("  MARKS");
                        for (int x=0;x<K;x++) printf(" %d", (int)marks[(size_t)id*K + x]);
                        printf("  mstar=%d\n", mstar(&gaps[(size_t)id*NP]));
                    }
                }
            }
        }
        i = j;
    }
    printf("SUMMARY k=%d D=%d sets=%zu rulers=%zu multiclasses=%lld splits=%lld\n",
           K, D, n, rulers.size(), multi, splits);
    return 0;
}
