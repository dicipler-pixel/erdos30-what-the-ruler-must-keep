// SCRIPT: ruler_hall.cpp
// Exact search for a fixed split, minimum gap and position in the first run.
#include <algorithm>
#include <array>
#include <cerrno>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>

using Mask = uint64_t;
constexpr int MAX_GAPS = 13;
int limit, first_gap, run_count;
std::array<int, MAX_GAPS> gaps, later_capacity;
int marks[MAX_GAPS][MAX_GAPS + 1];
Mask full;
uint64_t nodes;

int count(Mask bits) { return __builtin_popcountll(bits); }
int first(Mask bits) { return 1 + __builtin_ctzll(bits); }
int pairs(int n) { return n * (n + 1) / 2; }

int print_witness() {
    for (int run = 0; run < run_count; ++run) {
        std::printf("run %d:", run);
        for (int i = 0; i <= gaps[run]; ++i)
            std::printf(" %d", marks[run][i] - marks[run][0]);
        std::puts("");
    }
    return true;
}

bool walk(int run, int lo, int hi, Mask used) {
    ++nodes;
    const Mask missing = full ^ used;
    int* coord = marks[run];
    const int left = lo, right = gaps[run] - hi;
    if (left + right == 0) {
        if (run + 1 == run_count) return missing == 0 && print_witness();
        return walk(run + 1, 0, 0, used);
    }
    if (!missing) return false;

    // Future pairs are partitioned by their known endpoint, or by their
    // two unknown endpoints lying on the same side or on opposite sides.
    const int minimum = first(missing);
    const auto available_from = [missing](int lower) {
        return lower > limit ? 0 : count(missing >> (lower - 1));
    };
    int capacity = later_capacity[run] + pairs(left - 1) + pairs(right - 1);
    if (left && right)
        capacity += std::min(left * right,
            available_from(coord[hi] - coord[lo] + 2 * minimum));
    for (int i = lo; i <= hi; ++i) {
        if (left) capacity += std::min(left, available_from(coord[i] - coord[lo] + minimum));
        if (right) capacity += std::min(right, available_from(coord[hi] - coord[i] + minimum));
    }
    if (capacity < count(missing)) return false;
    int future = left + right;
    for (int j = run+1; j < run_count; ++j) future += gaps[j];
    if (count(missing) < future) return false;
    int sums[MAX_GAPS+1]{}, bins[64]{};
    Mask rest=missing;
    for (int j=1;j<=future;++j) { sums[j]=sums[j-1]+first(rest); rest &= rest-1; }
    auto add = [&](int d,int n=1){if(d<=limit) bins[d]+=n;};
    for(int j=1;j<=left;++j){
        for(int i=lo;i<=hi;++i) add(coord[i]-coord[lo]+sums[j]);
        for(int k=1;k<=right;++k) add(coord[hi]-coord[lo]+sums[j+k]);
        if(j<left) add(sums[j],left-j);
    }
    for(int j=1;j<=right;++j){
        for(int i=lo;i<=hi;++i) add(coord[hi]-coord[i]+sums[j]);
        if(j<right) add(sums[j],right-j);
    }
    for(int i=run+1;i<run_count;++i)
        for(int j=1;j<=gaps[i];++j) add(sums[j],gaps[i]+1-j);
    int eligible=0;
    for(int t=minimum;t<=limit;++t){
        eligible+=bins[t];
        if((missing>>(t-1))&1){if(!eligible)return false;--eligible;}
    }


    const bool extend_left = left >= right;
    Mask choices = missing;
    if (run == 0) choices &= ~((Mask{1} << first_gap) - 1);
    for (; choices; choices &= choices - 1) {
        const int gap = first(choices);
        const int x = extend_left ? coord[lo] - gap : coord[hi] + gap;
        Mask added = 0;
        const int direction = extend_left ? 1 : -1;
        for (int i = extend_left ? lo : hi; lo <= i && i <= hi; i += direction) {
            const int d = extend_left ? coord[i] - x : x - coord[i];
            if (d > limit) break;
            const Mask bit = Mask{1} << (d - 1);
            if (used & bit) {
                added = 0;
                break;
            }
            added |= bit;
        }
        if (!added) continue;
        if (extend_left) {
            coord[lo - 1] = x;
            if (walk(run, lo - 1, hi, used | added)) return true;
        } else {
            coord[hi + 1] = x;
            if (walk(run, lo, hi + 1, used | added)) return true;
        }
    }
    return false;
}

int number(const char* arg) {
    char* end;
    errno = 0;
    const long value = std::strtol(arg, &end, 10);
    if (errno || end == arg || *end || value < 0 || value > 63) std::exit(2);
    return static_cast<int>(value);
}

int main(int argc, char** argv) {
    if (argc < 5 || argc > MAX_GAPS + 4) return 2;
    limit = number(argv[1]);
    first_gap = number(argv[2]);
    const int position = number(argv[3]);
    run_count = argc - 4;
    int total = 0;
    for (int i = 0; i < run_count; ++i) {
        gaps[i] = number(argv[i + 4]);
        if (!gaps[i] || (i && gaps[i] > gaps[i - 1])) return 2;
        total += gaps[i];
    }
    if (total > MAX_GAPS || !first_gap || first_gap > limit ||
        position > (gaps[0] - 1) / 2) return 2;
    for (int i = run_count - 2; i >= 0; --i)
        later_capacity[i] = later_capacity[i + 1] + pairs(gaps[i + 1]);
    if (first_gap > later_capacity[0] + 1 ||
        pairs(gaps[0]) + later_capacity[0] < limit) return 2;

    full = (Mask{1} << limit) - 1;
    marks[0][position + 1] = first_gap;
    const bool exists = walk(0, position, position + 1, Mask{1} << (first_gap - 1));
    std::printf("L=%d split=", limit);
    for (int i = 0; i < run_count; ++i) std::printf("%s%d", i ? "+" : "", gaps[i]);
    std::printf(" min=%d position=%d exists=%d nodes=%llu\n",
        first_gap, position, exists, static_cast<unsigned long long>(nodes));
}
