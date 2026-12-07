# SCRIPT: verify_join.py -- independent Python DP and raw-inventory controls.
"""Independent checks for the labelled-cap + halving-prefix inventory DP."""
from collections import defaultdict
import re
from pathlib import Path

A11 = (1, 2, 4, 7, 10, 14, 19, 22, 29, 38, 46)


def thresholds(cap, mode):
    out = []
    for j in range(1, cap + 1):
        t = 1 + j * (j - 1) // 2
        if mode in ("labelled11", "labelled12") and j <= 11:
            t = A11[j - 1]
        if mode == "labelled12" and j == 12:
            t = 48
        if t <= cap:
            out.append((j, t))
    return out


def check_profile(profile, k, cap, mode):
    assert len(profile) == k == len(set(profile))
    assert profile == sorted(profile)
    assert all(1 <= g <= cap for g in profile)
    assert all(g % 2 or g // 2 in profile for g in profile)
    for j, t in thresholds(cap, mode):
        assert sum(g <= t for g in profile) >= j, (j, t, profile)
    return sum(profile)


def sparse_dp(k, cap, mode):
    """Independent Python state representation; returns exact maximum and one mask."""
    ranks = thresholds(cap, mode)
    # (count, capped count at each threshold) is used, rather than C++ deficits.
    dp = {(0, (0,) * len(ranks)): (0, 0)}
    for odd in range(1, cap + 1, 2):
        nxt = {}
        top = 0
        while (1 << top) * odd <= cap:
            top += 1
        chain = [odd * (1 << t) for t in range(top)]
        remaining = []
        for j, t in ranks:
            total = 0
            for future in range(odd + 2, t + 1, 2):
                total += sum((future << e) <= t for e in range(cap.bit_length() + 1))
            remaining.append(total)
        for (count, below), (value, mask) in dp.items():
            for s in range(len(chain) + 1):
                if count + s > k:
                    break
                selected = chain[:s]
                nb = tuple(min(j, below[i] + sum(g <= t for g in selected))
                           for i, (j, t) in enumerate(ranks))
                # Safe feasibility prune: remaining odd roots cannot repair these deficits.
                if any(nb[i] + remaining[i] < j for i, (j, t) in enumerate(ranks)):
                    continue
                if any(k - count - s < j - nb[i] for i, (j, t) in enumerate(ranks)):
                    continue
                nm = mask | sum(1 << g for g in selected)
                nv = value + sum(selected)
                key = (count + s, nb)
                if key not in nxt or nv > nxt[key][0]:
                    nxt[key] = (nv, nm)
        dp = nxt
        # Retaining only capped counts equal to the threshold is exactly rank feasibility.
    final = {(count, below): vm for (count, below), vm in dp.items()
             if count == k and all(below[i] >= j for i, (j, t) in enumerate(ranks))}
    assert final
    return max(final.values(), key=lambda x: x[0])


def exhaustive(k, cap, mode):
    """No DP: enumerate every odd-root prefix configuration for small cases."""
    ranks = thresholds(cap, mode)
    channels = []
    for odd in range(1, cap + 1, 2):
        chain = []
        while not chain or chain[-1] * 2 <= cap:
            chain.append(odd if not chain else chain[-1] * 2)
        channels.append(chain)
    best = (-1, None)
    def visit(i, chosen):
        nonlocal best
        if len(chosen) > k:
            return
        if i == len(channels):
            if len(chosen) != k:
                return
            ordered = sorted(chosen)
            if any(sum(g <= t for g in ordered) < j for j, t in ranks):
                return
            value = sum(ordered)
            if value > best[0]:
                best = (value, ordered)
            return
        for s in range(len(channels[i]) + 1):
            visit(i + 1, chosen + channels[i][:s])
    visit(0, [])
    return best


def main():
    receipt = Path("receipts/witness_runs.out").read_text()
    expected = {
        ("generic", 17, 27): 267, ("generic", 17, 28): 275,
        ("labelled11", 17, 28): 270, ("labelled11", 17, 29): 283,
        ("generic", 33, 53): 1032, ("generic", 33, 54): 1060,
        ("labelled11", 33, 54): 1051, ("labelled11", 33, 55): 1077,
        ("labelled12", 33, 54): 1051, ("labelled12", 33, 55): 1077,
    }
    profiles = {}
    for line in receipt.splitlines():
        match = re.match(r"mode=(\w+) k=(\d+) cap=(\d+).* max_sum=(\d+).* raw_gaps=([0-9,]+)", line)
        if not match:
            continue
        mode, k, cap, value = match.group(1), int(match.group(2)), int(match.group(3)), int(match.group(4))
        profile = list(map(int, match.group(5).split(",")))
        assert value == expected[(mode, k, cap)]
        assert check_profile(profile, k, cap, mode) == value
        profiles[(mode, k, cap)] = profile
        print(f"raw PASS mode={mode} k={k} cap={cap} sum={value} profile={profile}")

    # The old positive maxima fail the newly joined labelled cap, so they are true controls.
    for k, cap in ((17, 28), (33, 54)):
        old = profiles[("generic", k, cap)]
        failures = []
        for j, t in thresholds(cap, "labelled11"):
            if sum(g <= t for g in old) < j:
                failures.append((j, t))
        assert failures and failures[0] == (5, 10)
        print(f"negative-control PASS old generic k={k} cap={cap} violates {failures}")

    print("# Independent Python DP at all three reported orders")
    python_cases = (
        (5, "generic", 7, 19), (5, "generic", 8, 22),
        (5, "labelled11", 7, 19), (5, "labelled11", 8, 22),
        (9, "generic", 14, 69), (9, "generic", 15, 76),
        (9, "labelled11", 14, 69), (9, "labelled11", 15, 76),
        (17, "generic", 27, 267), (17, "generic", 28, 275),
        (17, "labelled11", 28, 270), (17, "labelled11", 29, 283),
        (33, "generic", 53, 1032), (33, "generic", 54, 1060),
        (33, "labelled11", 53, 1021), (33, "labelled11", 54, 1051),
        (33, "labelled11", 55, 1077),
        (65, "generic", 106, 4154), (65, "generic", 107, 4217),
        (65, "labelled11", 106, 4129), (65, "labelled11", 107, 4181),
    )
    for k, mode, cap, wanted in python_cases:
        value, mask = sparse_dp(k, cap, mode)
        profile = [g for g in range(1, cap + 1) if (mask >> g) & 1]
        assert value == wanted
        assert check_profile(profile, k, cap, mode) == value
        print(f"python-DP PASS k={k} mode={mode} cap={cap} max={value}")

    print("# Literal checks of the independently printed k=65 C++ profiles")
    k65_receipt = Path("receipts/dp_k65.out").read_text()
    wanted65 = {("generic", 106): 4154, ("generic", 107): 4217,
                ("labelled11", 106): 4129, ("labelled11", 107): 4181,
                ("labelled12", 106): 4129, ("labelled12", 107): 4181}
    seen65 = set()
    for line in k65_receipt.splitlines():
        match = re.match(r"mode=(\w+) k=65 cap=(\d+).* max_sum=(\d+).* raw_gaps=([0-9,]+)", line)
        if not match:
            continue
        mode, cap = match.group(1), int(match.group(2))
        if (mode, cap) not in wanted65:
            continue
        profile = list(map(int, match.group(4).split(",")))
        value = int(match.group(3))
        assert value == wanted65[(mode, cap)]
        assert check_profile(profile, 65, cap, mode) == value
        seen65.add((mode, cap))
        print(f"raw65 PASS mode={mode} cap={cap} sum={value} size={len(profile)}")
    assert seen65 == set(wanted65)

    print("# Full all-prefix enumeration, independent of every DP")
    small_values = {}
    for mode in ("generic", "labelled11"):
        for k, cap in ((3, 4), (4, 6), (5, 8), (5, 10)):
            value, profile = exhaustive(k, cap, mode)
            assert check_profile(profile, k, cap, mode) == value
            small_values[(mode, k, cap)] = value
            print(f"exhaustive PASS mode={mode} k={k} cap={cap} max={value} profile={profile}")
    seen_small = set()
    for line in Path("receipts/dp_exhaustive_crosschecks.out").read_text().splitlines():
        match = re.match(r"mode=(\w+) k=(\d+) cap=(\d+).* max_sum=(\d+)", line)
        if match:
            key = (match.group(1), int(match.group(2)), int(match.group(3)))
            assert int(match.group(4)) == small_values[key]
            seen_small.add(key)
    assert seen_small == set(small_values)
    print("exhaustive-vs-C++ PASS on all 8 small cases")

    # Planted corruption must be rejected rather than silently normalized.
    bad = profiles[("labelled11", 17, 29)][:]
    bad[0] = 3
    try:
        check_profile(bad, 17, 29, "labelled11")
    except AssertionError:
        print("planted-corruption PASS: altered rank/closure profile rejected")
    else:
        raise AssertionError("planted corruption was accepted")
    expected_crosscheck = [
        'k=17 M=27 status=target_infeasible value=262 target=273',
        'k=17 M=28 status=target_infeasible value=270 target=273',
        'k=17 M=29 status=target_feasible value=283 target=273',
        'k=33 M=53 status=target_infeasible value=1021 target=1057',
        'k=33 M=54 status=target_infeasible value=1051 target=1057',
        'k=33 M=55 status=target_feasible value=1077 target=1057',
    ]
    assert Path('receipts/original_state_crosscheck.out').read_text().splitlines() == expected_crosscheck
    print('third original-state representation PASS: all six exact maxima and feasibility statuses agree')
    print("ALL JOIN VERIFICATION CHECKS PASSED")


if __name__ == "__main__":
    main()
