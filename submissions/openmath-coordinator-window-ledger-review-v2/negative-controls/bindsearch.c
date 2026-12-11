// SCRIPT: BINDSEARCH
/* Exhaustive search: all k-mark Sidon sets 0 = x0 < x1 < ... < x_{k-1} <= Lmax whose
 * difference set contains [1,U]  (i.e. "cover >= U"), for the kill test.
 *
 * Provenance note: this copy is byte-identical (modulo this header comment) to the
 * program originally authored in lane m6 of swarm smx9dqfi0 and compiled and run
 * by the census lanes m2/m3 of swarm smxc9ghpo and by the coordinator's assist
 * runs; the as-run source hash is recorded in as-run-source-hashes.txt.
 *
 * Pruning:
 *   P1 his differences distinct (bitmap)
 *   P2 coverage: an uncovered d must still be realisable, i.e. some mark m with
 *      m + d in (last, Lmax], or d <= Lmax - last - 1 (two future marks).
 *   P3 far-pair budget: total far pairs must be exactly C(k,2)-U ; count forced ones.
 *   P4 uncovered <= #pairs that can still be added.
 * Usage: bindsearch k Lmax U [maxsol]
 * Prints every solution found (marks, span) and node count.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int K, LMAX, U, EXACTSPAN = 0;
static int marks[64];
static unsigned char used[8192];
static unsigned char covered[8192];   /* covered[d] for d <= U */
static int unc;
static long long nodes = 0, sols = 0, maxsol = 1000000;
static long long farLim;

static int prune_ok(int depth) {
    int last = marks[depth];
    int r = K - 1 - depth;
    /* P4: not enough remaining pairs to cover what is missing */
    long long canAdd = (long long)r * (r - 1) / 2 + (long long)r * (depth + 1);
    if (unc > canAdd) return 0;
    /* P3: forced far pairs */
    long long forced = 0;
    for (int i = 0; i <= depth; i++)
        if (marks[i] + U < last + 1) forced += 1;   /* even the next mark is far */
    forced *= 1;                                     /* counted below with r */
    long long forcedFar = 0;
    for (int i = 0; i <= depth; i++)
        if (marks[i] + U < last + 1) forcedFar += r;
    for (int i = 0; i <= depth; i++)
        for (int j = i + 1; j <= depth; j++)
            if (marks[j] - marks[i] > U) forcedFar++;
    if (forcedFar > farLim) return 0;
    /* P2: every uncovered d still realisable */
    for (int d = 1; d <= U; d++) {
        if (covered[d]) continue;
        if (d <= LMAX - last - 1) continue;          /* two future marks can do it */
        /* need an existing mark m with last < m + d <= LMAX */
        int lo = last + 1 - d, hi = LMAX - d, ok = 0;
        for (int i = 0; i <= depth; i++)
            if (marks[i] >= lo && marks[i] <= hi) { ok = 1; break; }
        if (!ok) return 0;
    }
    return 1;
}

static void report(void) {
    sols++;
    if (sols <= maxsol) {
        printf("SOL");
        for (int i = 0; i < K; i++) printf(" %d", marks[i]);
        printf("  span=%d\n", marks[K - 1] - marks[0]);
        fflush(stdout);
    }
}

static void rec(int depth) {
    nodes++;
    if (depth == K - 1) {
        if (unc == 0 && (!EXACTSPAN || marks[K - 1] == LMAX)) report();
        return;
    }
    int x = marks[depth];
    int room = K - 1 - depth;
    for (int y = x + 1; y <= LMAX - room + 1; y++) {
        int ds[64], nd = 0, ok = 1;
        for (int i = 0; i <= depth; i++) {
            int d = y - marks[i];
            if (used[d]) { ok = 0; break; }
            ds[nd++] = d;
        }
        if (!ok) continue;
        for (int i = 0; i < nd; i++) used[ds[i]] = 1;
        int newly = 0, newd[64];
        for (int i = 0; i < nd; i++) {
            int d = ds[i];
            if (d <= U && !covered[d]) { covered[d] = 1; newd[newly++] = d; }
        }
        unc -= newly;
        marks[depth + 1] = y;
        if (prune_ok(depth + 1)) rec(depth + 1);
        for (int i = 0; i < nd; i++) used[ds[i]] = 0;
        for (int i = 0; i < newly; i++) covered[newd[i]] = 0;
        unc += newly;
    }
}

int main(int argc, char **argv) {
    K = atoi(argv[1]); LMAX = atoi(argv[2]); U = atoi(argv[3]);
    if (argc > 4) maxsol = atoll(argv[4]);
    if (argc > 5) EXACTSPAN = atoi(argv[5]);
    farLim = (long long)K * (K - 1) / 2 - U;
    memset(used, 0, sizeof used);
    memset(covered, 0, sizeof covered);
    unc = U;
    marks[0] = 0;
    rec(0);
    printf("nodes=%lld sols=%lld (k=%d Lmax=%d U=%d farLim=%lld)\n",
           nodes, sols, K, LMAX, U, farLim);
    return 0;
}
