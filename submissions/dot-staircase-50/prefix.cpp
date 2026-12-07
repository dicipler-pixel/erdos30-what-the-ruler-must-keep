// SCRIPT: prefix.cpp
// Independent left-to-right gap enumeration using an unavoidable overflow budget.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>

using Mask = uint64_t;
int limit, sizes[13], marks[13][14], runs, future[13], first_gap;
Mask full;
uint64_t nodes;

int count(Mask x) { return __builtin_popcountll(x); }
int pairs(int n) { return n * (n + 1) / 2; }

bool search(int run, int placed, Mask used) {
    ++nodes;
    const int remaining = sizes[run] - placed;
    const int spent = pairs(placed);
    const Mask missing = full ^ used;
    const int allowance = pairs(sizes[run]) - spent + future[run] - count(missing);
    if (allowance < 0) return false;
    if (!remaining) {
        if (run + 1 != runs) return search(run + 1, 0, used);
        if (missing) return false;
        for (int i = 0; i < runs; ++i) {
            std::printf("run %d:", i);
            for (int j = 0; j <= sizes[i]; ++j) std::printf(" %d", marks[i][j]);
            std::puts("");
        }
        return true;
    }
    if (!missing) return false;
    int* a = marks[run];
    const int end = a[placed];

    // For the kth yet-unplaced mark, the sum of its k adjacent gaps
    // is at least the sum of the k smallest unused labels.
    // Count known-to-future pairs that must exceed the cutoff.
    int overflow = 0, min_span = 0, boundary = 0;
    Mask smallest = missing;
    for (int k = 1; k <= remaining; ++k) {
        if (!smallest) return false;
        min_span += 1 + __builtin_ctzll(smallest);
        smallest &= smallest - 1;
        while (boundary <= placed && end + min_span - a[boundary] > limit)
            ++boundary;
        overflow += boundary;
        if (overflow > allowance) return false;
    }

    Mask choices = missing;
    if (run == 0 && !placed) choices &= Mask{1} << (first_gap - 1);
    for (; choices; choices &= choices - 1) {
        const int gap = 1 + __builtin_ctzll(choices);
        // Reflection of the first run orders its two extreme gaps.
        if (!run && remaining == 1 && gap < first_gap) continue;
        const int x = end + gap;
        Mask added = 0;
        for (int j = placed; j >= 0; --j) {
            const int d = x - a[j];
            if (d > limit) break;
            const Mask bit = Mask{1} << (d - 1);
            if (used & bit) {
                added = 0;
                break;
            }
            added |= bit;
        }
        if (added) {
            a[placed + 1] = x;
            if (search(run, placed + 1, used | added)) return true;
        }
    }
    return false;
}

int main(int argc, char** argv) {
    if (argc < 4 || argc > 16) return 2;
    limit = std::atoi(argv[1]); first_gap = std::atoi(argv[2]); runs = argc - 3;
    if (limit < 1 || limit > 63 || first_gap < 1 || first_gap > limit) return 2;
    int total = 0;
    for (int i = 0; i < runs; ++i) {
        sizes[i] = std::atoi(argv[i + 3]);
        if (sizes[i] < 1 || sizes[i] > 13 || (i && sizes[i] > sizes[i - 1])) return 2;
        total += sizes[i];
    }
    if (total > 13) return 2;
    for (int i = runs - 2; i >= 0; --i)
        future[i] = future[i + 1] + pairs(sizes[i + 1]);
    if (pairs(sizes[0]) + future[0] < limit) return 2;
    full = (Mask{1} << limit) - 1;
    const bool found = search(0, 0, 0);
    std::printf("L=%d split=", limit);
    for (int i = 0; i < runs; ++i) std::printf("%s%d", i ? "+" : "", sizes[i]);
    std::printf(" first=%d exists=%d nodes=%llu\n", first_gap, found,
                static_cast<unsigned long long>(nodes));
}
