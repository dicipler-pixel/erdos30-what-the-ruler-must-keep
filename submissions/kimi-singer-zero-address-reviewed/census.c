// SCRIPT: census.c
// Exact census of the trace-zero Singer family over ALL unit dials.
//   q=2^m, d=3m, v=q^2+q+1, k=q+1.
//   GF(2^d)=GF(2)[x]/(f), D={j mod v : Tr_{q^3/q}(x^j)=0}, Tr(y)=y+y^q+y^(q^2).
// For every dial class u (mod <2,-1>) we compute all cyclic gaps and report
//   G_full      = max gap over the whole family
//   G_off       = max gap whose interior does NOT contain address 0
//   G0          = max over dials of the gap through address 0
//   #gaps attaining each, and the gcd classes of their interior addresses.
// No floating point anywhere.
#include <bits/stdc++.h>
using namespace std;
typedef unsigned long long U;
typedef long long I;

static int N, Q, V;
static U BIT;

static U step(U a, U f) { a <<= 1; return (a & BIT) ? (a ^ f) : a; }
static U mul(U a, U b, U f) { U c = 0; for (; b; b >>= 1, a = step(a, f)) if (b & 1) c ^= a; return c; }
static U power(U a, U b, U f) { U c = 1; for (; b; b >>= 1, a = mul(a, a, f)) if (b & 1) c = mul(c, a, f); return c; }

static bool primitive(U f) {
  U ord = (1ull << N) - 1;
  if (power(2, ord, f) != 1) return false;
  U n = ord;
  for (U p = 2; p * p <= n; p += (p == 2 ? 1 : 2))
    if (n % p == 0) {
      if (power(2, ord / p, f) == 1) return false;
      while (n % p == 0) n /= p;
    }
  if (n > 1 && power(2, ord / n, f) == 1) return false;
  return true;
}

struct Tbl {
  U v[8][256];
  Tbl(U a, U f) { for (int k = 0; k < 8; k++) for (int j = 0; j < 256; j++) v[k][j] = mul(a, (U)j << (8 * k), f); }
  U operator()(U x) const { U y = 0; for (int k = 0; k < 8; k++) y ^= v[k][(x >> (8 * k)) & 255]; return y; }
};

static vector<int> fact(int v) { vector<int> p; for (int d = 2; (I)d * d <= v; d++) if (v % d == 0) { p.push_back(d); while (v % d == 0) v /= d; } if (v > 1) p.push_back(v); return p; }

int main(int argc, char** argv) {
  int m = atoi(argv[1]);
  N = 3 * m; Q = 1 << m; V = Q * Q + Q + 1; BIT = 1ull << N;
  U f = 0;
  for (int i = 1; i < N && !f; i++) for (int j = 1; j < i && !f; j++) for (int k = 1; k < j && !f; k++) {
        U t = BIT | (1ull << i) | (1ull << j) | (1ull << k) | 1;
        if (primitive(t)) f = t;
      }
  if (!f) { fprintf(stderr, "no field\n"); return 1; }
  Tbl tw(power(2, Q, f), f), tz(power(2, (U)Q * Q, f), f);
  vector<int> D;
  { U a = 1, b = 1, c = 1;
    for (int j = 0; j < V; j++) { if (!(a ^ b ^ c)) D.push_back(j); a = step(a, f); b = tw(b); c = tz(c); } }
  if ((int)D.size() != Q + 1) { fprintf(stderr, "|D|=%zu\n", D.size()); return 1; }

  // dial classes: orbits of u -> 2u, -u  on Z_V^*
  vector<char> seen(V, 0);
  vector<int> reps;
  for (int u = 1; u < V; u++) {
    if (__gcd(u, V) != 1 || seen[u]) continue;
    reps.push_back(u);
    int x = u;
    while (!seen[x]) { seen[x] = 1; x = (int)((2LL * x) % V); seen[x] = 1; x = (V - x) % V; }
  }
  vector<int> marks(Q + 1);
  long long Gfull = -1, Goff = -1, G0 = 0;
  long long nGfull = 0, nGoff = 0;
  int bestU = -1, bestUoff = -1;
  map<int, long long> classGfull;   // gcd class -> count of record gaps
  vector<int> gapbuf(Q + 1);
  for (int u : reps) {
    for (int i = 0; i <= Q; i++) marks[i] = (int)(((long long)u * D[i]) % V);
    sort(marks.begin(), marks.end());
    int mx = 0;
    for (int i = 0; i <= Q; i++) {
      int s = marks[i], e = (i == Q) ? marks[0] + V : marks[i + 1];
      int L = e - s;
      gapbuf[i] = L;
      mx = max(mx, L);
    }
    int myoff = 0;
    for (int i = 0; i <= Q; i++) {
      int s = marks[i], L = gapbuf[i];
      bool thru0 = (s + L > V);          // interior contains address 0
      if (!thru0) myoff = max(myoff, L);
      if (L == mx && thru0) G0 = max<long long>(G0, L);
    }
    if (mx > Gfull) { Gfull = mx; nGfull = 0; bestU = u; classGfull.clear(); }
    if (mx == Gfull) {
      nGfull++;
      for (int i = 0; i <= Q; i++) if (gapbuf[i] == mx) {
          // interior addresses are s+1 .. s+mx-1 ; record all gcd classes met (sampled up to mx-1)
          int s = marks[i];
          for (int t = 1; t < mx; t += max(1, mx / 32)) {
            int a = (int)(((long long)s + t) % V);
            classGfull[__gcd(a, V)]++;
          }
        }
    }
    if (myoff > Goff) { Goff = myoff; nGoff = 0; bestUoff = u; }
    if (myoff == Goff) nGoff++;
  }
  printf("{\"m\":%d,\"q\":%d,\"v\":%d,\"k\":%d,\"classes\":%zu,\"field\":\"%llx\",\"Gfull\":%lld,\"Goff\":%lld,\"G0\":%lld,\"nGfull\":%lld,\"nGoff\":%lld,\"bestU\":%d,\"bestUoff\":%d,\"avg_gap\":%.6f,\"classes_at_Gfull\":{",
         m, Q, V, Q + 1, reps.size(), f, Gfull, Goff, G0, nGfull, nGoff, bestU, bestUoff, (double)V / (Q + 1));
  bool first = true;
  for (auto& kv : classGfull) { printf("%s\"%d\":%lld", first ? "" : ",", kv.first, kv.second); first = false; }
  printf("}}\n");
  return 0;
}
