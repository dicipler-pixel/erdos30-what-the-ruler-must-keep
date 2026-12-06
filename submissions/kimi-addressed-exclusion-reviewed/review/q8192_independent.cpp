// SCRIPT: independent.cpp -- second-implementation q=8192 exact extreme-gap audit.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>
using U = std::uint64_t;
static constexpr int N = 39;
static constexpr U MOD = (U(1) << N) | (U(1) << 4) | 1;
static constexpr U TOP = U(1) << N;
static U mul(U a, U b) {
  U r = 0;
  for (int i = 0; i < N; ++i) {
    if ((b >> i) & 1) r ^= a;
    a <<= 1;
    if (a & TOP) a ^= MOD;
  }
  return r;
}
static U power(U a, U e) {
  U r = 1;
  while (e) { if (e & 1) r = mul(r, a); a = mul(a, a); e >>= 1; }
  return r;
}
static std::vector<std::pair<U,int>> factor(U n) {
  std::vector<std::pair<U,int>> out;
  for (U p = 2; p*p <= n; ++p) if (n % p == 0) {
    int e = 0; do { n /= p; ++e; } while (n % p == 0); out.push_back({p,e});
  }
  if (n > 1) out.push_back({n,1});
  return out;
}
int main() {
  constexpr int q = 8192, V = 67117057, k = 8193;
  U order = (U(1) << N) - 1;
  auto fac = factor(order);
  bool primitive = power(2,order) == 1;
  for (auto [p,e] : fac) if (power(2,order/p) == 1) primitive = false;
  std::printf("primitive_x39_x4_1=%d order_factors", int(primitive));
  for (auto [p,e] : fac) std::printf(" %llu^%d", (unsigned long long)p,e);
  std::printf("\n");
  if (!primitive) return 1;
  U frob1 = power(2,q), frob2 = power(2,U(q)*q);
  U a = 1, b = 1, c = 1;
  std::vector<int> D;
  for (int j = 0; j < V; ++j) {
    if ((a ^ b ^ c) == 0) D.push_back(j);
    U olda = a, oldb = b, oldc = c;
    U x = olda; a = mul(olda,2); b = mul(oldb,frob1); c = mul(oldc,frob2);
    (void)x;
  }
  if (int(D.size()) != k || D[0] == 0) return 2;
  // Literal directed-difference bitmap, independent of the scan routine.
  std::vector<U> differences((V+63)/64);
  U duplicates = 0;
  for (int x : D) for (int y : D) if (x != y) {
    int d = (x-y+V)%V;
    duplicates += (differences[d/64] >> (d%64)) & 1;
    differences[d/64] |= U(1) << (d%64);
  }
  std::printf("D_size=%zu duplicates=%llu zero_in_D=%d\n",D.size(),(unsigned long long)duplicates,int(D[0]==0));
  if (duplicates) return 3;
  std::vector<char> visited(V,0);
  U unitsSeen = 0, classCount = 0, minTies = 0, anchTies = 0;
  int minMax = V, minU = 0, maxAnch = 0, anchU = 0, maxAll = 0, maxOff = 0;
  std::vector<int> marks(k), gaps(k);
  for (int u = 1; u < V; ++u) {
    if (visited[u]) continue;
    if (std::gcd(u,V) != 1) { visited[u] = 1; continue; }
    U orbitSize = 0;
    int w = u;
    while (!visited[w]) {
      if (!visited[w]) { visited[w]=1; ++orbitSize; }
      int neg = V-w;
      if (!visited[neg]) { visited[neg]=1; ++orbitSize; }
      w = int((U(2)*w)%V);
    }
    ++classCount; unitsSeen += orbitSize;
    for (int i = 0; i < k; ++i) marks[i] = int((U(u)*D[i])%V);
    int anch = *std::min_element(marks.begin(),marks.end()) + V
             - *std::max_element(marks.begin(),marks.end());
    if (anch > maxAnch) { maxAnch=anch; anchU=u; anchTies=orbitSize; }
    else if (anch == maxAnch) anchTies += orbitSize;
    std::sort(marks.begin(),marks.end());
    int localMax = 0, localOff = 0;
    for (int i = 0; i < k; ++i) {
      int end = (i+1<k ? marks[i+1] : marks[0]+V);
      gaps[i] = end-marks[i]; localMax = std::max(localMax,gaps[i]);
      if (marks[i]+gaps[i] <= V) localOff = std::max(localOff,gaps[i]);
    }
    maxAll = std::max(maxAll,localMax); maxOff = std::max(maxOff,localOff);
    if (localMax < minMax) { minMax=localMax; minU=u; minTies=orbitSize; }
    else if (localMax == minMax) minTies += orbitSize;
  }
  U phi = 0; for (int u=1;u<V;++u) if (std::gcd(u,V)==1) ++phi;
  std::printf("classes=%llu units_seen=%llu phi=%llu minMax=%d unit=%d ties=%llu\n",
    (unsigned long long)classCount,(unsigned long long)unitsSeen,(unsigned long long)phi,minMax,minU,(unsigned long long)minTies);
  std::printf("maxAnch=%d unit=%d ties=%llu maxAll=%d maxOff=%d\n",maxAnch,anchU,(unsigned long long)anchTies,maxAll,maxOff);
  if (unitsSeen != phi) return 4;
  return 0;
}
