// SCRIPT: original_state_crosscheck.cpp -- explicit rank-deficit state cross-check.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <unordered_map>
#include <utility>
#include <vector>
using i64 = long long;
using Key = unsigned long long;
// Explicit rank-deficit representation: deficits[j] is max(0, j - #selected <= T_j).
struct DP {
  int k, M, R;
  std::vector<int> thresholds, defs;
  std::vector<Key> radix;
  std::vector<std::unordered_map<Key, i64>> dp, next;
  std::vector<Key> codes(const std::vector<int> &c) const {
    std::vector<Key> ret(c.size());
    Key mask = (1ULL << R) - 1;
    for (size_t i = 0; i < c.size(); ++i) ret[i] = ((Key)(c[i] & mask) << 8) | (c[i] >> R);
    return ret;
  }
  DP(int kk, int MM) : k(kk), M(MM) {
    const int A[12] = {0,1,2,4,7,10,14,19,22,29,38,46}; for (int j = 1; j <= M; ++j) { int T = (j <= 11 ? A[j] : 1 + j * (j - 1) / 2); if (T <= M) thresholds.push_back(T); }
    R = thresholds.size();
    if (R > 54) { std::cerr << "too many rank bits\n"; std::exit(2); }
    dp.resize(k + 1); next.resize(k + 1);
    radix.resize(R);
    Key base = 1;
    for (int j = 1; j <= R; ++j) {
      radix[j - 1] = base;
      if (base > ~Key{0} / (j + 1ULL)) {
        std::cerr << "radix overflow\n";
        std::exit(2);
      }
      base *= (j + 1ULL);
    }
    std::vector<int> initial(R);
    for (int j = 0; j < R; ++j) initial[j] = j + 1;
    dp[0].reserve(1); dp[0][encode(initial)] = 0;
  }
  Key encode(const std::vector<int> &d) const {
    Key code = 0;
    for (int j = 0; j < R; ++j) code += (Key)d[j] * radix[j];
    return code;
  }
  void decode(Key code, std::vector<int> &out) const {
    out.resize(R);
    for (int j = 0; j < R; ++j) { out[j] = (int)(code % (j + 2)); code /= (j + 2); }
    if (code != 0) { std::cerr << "decode overflow\n"; std::exit(3); }
  }
  int countBelow(int u, int s, int T) const {
    if (u > T) return 0;
    int L = 0; while (u <= T && L < s) { ++L; u *= 2; }
    return L;
  }
  bool run() {
    for (int u = 1; u <= M; u += 2) {
      for (auto &m : next) m.clear();
      for (int cost = 0; cost <= k; ++cost) {
        for (const auto &kv : dp[cost]) {
          std::vector<int> d; decode(kv.first, d);
          for (int s = 0; s <= k - cost && (s == 0 || (1 << (s - 1)) * (i64)u <= M); ++s) {
            std::vector<int> nd = d;
            for (int j = 0; j < R; ++j) nd[j] = std::max(0, nd[j] - countBelow(u, s, thresholds[j]));
            Key nc = encode(nd); i64 nv = kv.second + (i64)u * ((1LL << s) - 1);
            auto &slot = next[cost + s][nc];
            if (nv > slot) slot = nv;
          }
        }
      }
      dp.swap(next);
    }
    std::vector<int> zero(R, 0);
    auto it = dp[k].find(encode(zero));
    if (it == dp[k].end()) {
      std::cout << "k=" << k << " M=" << M << " status=infeasible R=" << R << " states=";
      i64 total = 0; for (auto &m : dp) total += m.size(); std::cout << total << "\n";
      return false;
    }
    bool hit = it->second >= k * k - k + 1;
    std::cout << "k=" << k << " M=" << M << " status=" << (hit ? "target_feasible" : "target_infeasible")
              << " value=" << it->second << " target=" << k * k - k + 1 << "\n";
    return hit;
  }
};
int main(int argc, char **argv) {
  if (argc != 3) { std::cerr << "usage: rank_dp k M\n"; return 2; }
  DP d(atoi(argv[1]), atoi(argv[2])); return d.run() ? 0 : 1;
}
