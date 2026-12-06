// SCRIPT: STAIRCASE_INDEPENDENT_CHECK
// Independent gap-vector traversal (C++ port of `independent` in
// archive/.../atlas-labelled-integer-floor-dot/replay.js). Builds one run of h gaps,
// gap by gap; every new gap closes the new suffix sums ending at it; a label <= L
// may be used once. The only prune: labels already formed plus the most that the
// unformed pairs could still add must reach `need`. No positional supplier bound.
// Usage: ./independent L h need   -> prints exists and visited count
// For a split run p = (h, 1): the single gap uses one label, so the h-run must
// supply need = L - 1 labels by itself.
#include <cstdio>
#include <cstdlib>
typedef long long ll;
static int L, H, NEED;
static unsigned char taken[512];
static int g[64];
static ll visited = 0;
static bool rec(int i, int k) {
    visited++;
    if (k + (H * (H + 1) - i * (i + 1)) / 2 < NEED) return false;
    if (i == H) return k >= NEED;
    int added[64];
    for (int x = 1; x <= L; x++) {
        int d = x, used = 0; bool ok = true;
        for (int j = i; d <= L; j--) {
            if (taken[d]) { ok = false; break; }
            taken[d] = 1; added[used++] = d;
            if (j == 0) break;
            d += g[j - 1];
        }
        if (ok) {
            g[i] = x;
            if (rec(i + 1, k + used)) return true;
        }
        while (used) taken[added[--used]] = 0;
    }
    return false;
}
int main(int argc, char** argv) {
    L = atoi(argv[1]); H = atoi(argv[2]); NEED = atoi(argv[3]);
    bool e = rec(0, 0);
    printf("{\"L\":%d,\"h\":%d,\"need\":%d,\"exists\":%s,\"visited\":%lld", L, H, NEED, e ? "true" : "false", visited);
    if (e) { printf(",\"gaps\":["); for (int i = 0; i < H; i++) printf(i ? ",%d" : "%d", g[i]); printf("]"); }
    printf("}\n");
}
