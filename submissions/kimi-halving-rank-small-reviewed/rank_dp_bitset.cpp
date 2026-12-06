// SCRIPT: rank_dp_bitset.cpp
// Exact rank+halving DP carrying a fixed-size raw inventory (M <= 128).
#include <algorithm>
#include <cstdint>
#include <bitset>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <unordered_map>
#include <utility>
#include <vector>
using i64 = long long;
using Key = unsigned long long;
// Explicit rank-deficit representation and a 128-bit set of the selected lengths.
struct Cell {
  i64 value = 0;
  std::bitset<128> bits;
};
struct DP {
  int k, M, R;
  std::vector<int> thresholds, defs;
  std::vector<Key> radix;
  std::vector<std::unordered_map<Key, Cell>> dp, next;
  std::vector<Key> codes(const std::vector<int> &c) const {
    std::vector<Key> ret(c.size());
    Key mask = (1ULL << R) - 1;
    for (size_t i = 0; i < c.size(); ++i) ret[i] = ((Key)(c[i] & mask) << 8) | (c[i] >> R);
    return ret;
  }
  DP(int kk, int MM) : k(kk), M(MM) {
    for (int j = 1; j <= M; ++j) { int T = 1 + j * (j - 1) / 2; if (T <= M) thresholds.push_back(T); }
    R = thresholds.size();
    if (R > 54) { std::cerr << "too many rank bits\n"; std::exit(2); }
    dp.resize(k + 1); next.resize(k + 1);
    radix.resize(R);
    Key base = 1;
    for (int j = 1; j <= R; ++j) { radix[j - 1] = base; base *= (j + 1ULL); }
    std::vector<int> initial(R);
    for (int j = 0; j < R; ++j) initial[j] = j + 1;
    dp[0].reserve(1); dp[0][encode(initial)] = Cell{};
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
            Key nc = encode(nd); i64 nv = kv.second.value + (i64)u * ((1LL << s) - 1);
            auto &slot = next[cost + s][nc];
            if (nv > slot.value) {
              slot.value = nv;
              slot.bits = kv.second.bits;
              for (int i = 0; i < s; ++i) slot.bits.set(u * (1 << i) - 1);
            }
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
    bool hit = it->second.value >= k * k - k + 1;
    std::cout << "k=" << k << " M=" << M << " status=" << (hit ? "target_feasible" : "target_infeasible")
              << " value=" << it->second.value << " target=" << k * k - k + 1 << "\n";
    std::vector<int> gaps;
    for (int g = 1; g <= M; ++g) if (it->second.bits.test(g-1)) gaps.push_back(g);
    i64 sum = 0; for (int g : gaps) sum += g;
    bool valid = (int)gaps.size() == k && sum == it->second.value;
    valid = valid && std::adjacent_find(gaps.begin(), gaps.end()) == gaps.end();
    for (int g : gaps) {
      valid = valid && 0 < g && g <= M;
      if (g % 2 == 0) valid = valid && std::binary_search(gaps.begin(), gaps.end(), g / 2);
    }
    for (int j = 1, T = 1; T <= M; ++j, T = 1 + j * (j - 1) / 2)
      valid = valid && std::lower_bound(gaps.begin(), gaps.end(), T + 1) - gaps.begin() >= j;
    std::cout << "witness_verified=" << valid << " sum=" << sum << " gaps=";
    for (int g : gaps) std::cout << g << ' ';
    std::cout << '\n';
    if (!valid) std::exit(4);
    return hit;
  }
};
int main(int argc, char **argv) {
  if (argc != 3) { std::cerr << "usage: rank_dp k M\n"; return 2; }
  int k = atoi(argv[1]), M = atoi(argv[2]); if (M < 1 || M > 128) { std::cerr << "scope: 1 <= M <= 128\n"; return 2; }
  DP d(k, M); return d.run() ? 0 : 1;
}
