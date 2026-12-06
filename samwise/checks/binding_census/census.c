// SCRIPT: SAMWISE_BINDING_CENSUS
// Samwise's own binding census for PR #5 (paper Notation section): k-mark Sidon sets
// 0 = a0 < ... < a_{k-1} = s, N = s+1, u = round((3/sqrt 8) N^{3/4}), binding iff
// every d in [1,u-1] is a difference.  Mirror images are counted separately.
// Usage: ./census k s_lo s_hi   -> one line per binding set: "s u a0 ... a_{k-1}"
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int k, s, L, m[40], cnt[400], uncovered;
static long long total;
static void place(int n) {             // n marks placed (m[0..n-1]); s is pre-registered
  int r = k - 1 - n;                    // interior marks still to place
  if (r == 0) {
    if (uncovered == 0) { total++; printf("%d %d", s, L + 1);
      for (int i = 0; i < n; i++) printf(" %d", m[i]); printf(" %d\n", s); }
    return;
  }
  // Every uncovered short distance must come from a pair with an unplaced mark.
  // Unplaced marks x lie in (m[n-1], s), so a placed mark a gives a short pair with x
  // only if a > m[n-1] - L (x - a <= L and x >= m[n-1] + 1).  Bound: pairs among the
  // r unplaced marks, unplaced x near-placed a, and each x with s.
  int nearc = 0; for (int i = 0; i < n; i++) if (m[i] > m[n - 1] - L) nearc++;
  if (uncovered > r * (r - 1) / 2 + r * nearc + r) return;
  for (int x = m[n - 1] + 1; x <= s - r; x++) {
    int d[41], nd = 0, bad = 0;
    for (int i = 0; i < n && !bad; i++) { int t = x - m[i]; if (cnt[t]) bad = 1; else { cnt[t] = 1; d[nd++] = t; } }
    if (!bad) { int t = s - x; if (cnt[t]) bad = 1; else { cnt[t] = 1; d[nd++] = t; } }
    if (!bad) {
      int cov = 0; for (int j = 0; j < nd; j++) if (d[j] <= L) cov++;
      uncovered -= cov; m[n] = x; place(n + 1); uncovered += cov;
    }
    for (int j = 0; j < nd; j++) cnt[d[j]] = 0;
  }
}
int main(int argc, char **argv) {
  k = atoi(argv[1]); int lo = atoi(argv[2]), hi = atoi(argv[3]);
  for (s = lo; s <= hi; s++) {
    int u = (int)floor(3.0 / sqrt(8.0) * pow((double)(s + 1), 0.75) + 0.5);
    L = u - 1;
    for (int i = 0; i < 400; i++) cnt[i] = 0;
    cnt[s] = 1; m[0] = 0;
    uncovered = L - (s <= L ? 1 : 0);
    place(1);
  }
  fprintf(stderr, "k=%d spans %d..%d binding %lld\n", k, lo, hi, total);
  return 0;
}
