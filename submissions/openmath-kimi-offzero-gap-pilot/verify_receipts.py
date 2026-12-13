# SCRIPT: verify_receipts.py -- immutable checks on freshly generated scratch receipts.
import hashlib
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
work = Path(sys.argv[1]).resolve()
assert work.is_dir()


def digest(name):
    return hashlib.sha256((root / name).read_bytes()).hexdigest()


assert digest("FROZEN_CLASSES.json") == "6bbf33072a9a340a492f202189fe8cf11ae95736c56336b3181a6633abbeb677"
frozen = json.loads((root / "FROZEN_CLASSES.json").read_text())
units = [int(x) for x in (root / "units.input").read_text().split()]
assert frozen["canonical_units"] == units and frozen["count"] == len(units) == 64
assert frozen["additional_control_only_not_in_pilot"] == [19613435]
assert frozen["target"] == 1200222 and frozen["frozen_before_search"] is True
for unit in units:
    orbit = set()
    w = unit
    for _ in range(45):
        orbit.update((w, frozen["v"] - w))
        w = 2 * w % frozen["v"]
    assert len(orbit) == 90 and unit == min(orbit)

rows = []
for line in (root / "frozen_results.txt").read_text().splitlines():
    fields = {key: int(value) for key, value in re.findall(r"(\w+)=(\d+)", line)}
    assert fields["after"] - fields["before"] == fields["gap"]
    assert 0 < fields["before"] < fields["after"] < frozen["v"]
    rows.append(fields)
assert len(rows) == 64 and [row["unit"] for row in rows] == units
assert max(rows, key=lambda row: row["gap"]) == {
    "unit": 111, "gap": 498115, "before": 38481724, "after": 38979839
}


def lines(name):
    return (work / name).read_text().splitlines()


def line_with(prefix, actual):
    matches = [line for line in actual if line.startswith(prefix)]
    assert len(matches) == 1, (prefix, actual)
    return matches[0]


pilot = lines("pilot.out")
assert line_with("PILOT", pilot) == "PILOT q=32768 frozen=64 survivors=0 pruned=64 exact_at_or_above_threshold=0"
assert line_with("BEST", pilot) == "BEST unit=111 gap=498115 before=38481724 after=38979839 above_threshold=0"
assert line_with("FROZEN_RESULTS", pilot).startswith("FROZEN_RESULTS unchanged=1 ")
negative = line_with("NEGATIVE", pilot)
for term in ("B_before=5", "wrapping_parent=13", "safe_full_bound=6",
             "off_zero_after_adding_1=6", "full_wrap_not_used=13",
             "singleton=23", "right_child=16", "ordinary_children=10"):
    assert term in negative, term

q8192 = (work / "q8192_one_dial.out").read_bytes()
assert q8192 == (root / "q8192_one_dial.out").read_bytes()
positive = (work / "positive_control.out").read_bytes()
assert positive == (root / "positive_control.out").read_bytes()
q16384 = (work / "q16384_control.out").read_bytes()
assert q16384 == (root / "q16384_control.out").read_bytes()

screen = lines("screen_trial.out")
assert line_with("SCREEN_WORK", screen) == (
    "SCREEN_WORK projections=1425409 sorted_inputs=1425409 "
    "comparison_calls=23448332 reused_full_sorts=0"
)
assert line_with("DIRECT_WORK", screen) == (
    "DIRECT_WORK projections=2097216 sorted_inputs=2097216 comparison_calls=40087516"
)
assert line_with("SCREEN_STAGES", screen) == "SCREEN_STAGES 256 1024 4096 16384 32769"
assert line_with("SCREEN_RETAINED", screen) == "SCREEN_RETAINED 64 64 64 1 0"
assert line_with("SCREEN_PROJECTIONS_BY_STAGE", screen) == (
    "SCREEN_PROJECTIONS_BY_STAGE 16384 65536 262144 1048576 32769"
)
stage_sizes = (256, 1024, 4096, 16384, 32769)
stage_survivors = (64, 64, 64, 1, 0)
actual_projections = (16384, 65536, 262144, 1048576, 32769)
reached = len(units)       # Work is incurred on reaching a stage.
previous_size = 0          # Survivors govern only whether there is a next stage.
incremental_indices = 0    # Hypothetical cached-index work, not actual projections.
for size, survivors, count in zip(stage_sizes, stage_survivors, actual_projections):
    assert count == reached * size
    incremental_indices += reached * (size - previous_size)
    previous_size = size
    reached = survivors    # Carry only dials that were not pruned here.
assert incremental_indices == 1064961, incremental_indices
assert sum(actual_projections) == 1425409
assert line_with("SCREEN_NO_FALSE_NEGATIVE", screen) == (
    "SCREEN_NO_FALSE_NEGATIVE validation_targets=1200222,498115,498116 false_negatives=0 "
    "false_positives_by_target=0 false_positives_by_target=0 false_positives_by_target=0"
)
assert line_with("POSITIVE_SCREEN", screen) == (
    "POSITIVE_SCREEN keep_600111=1 exact_miss_600112=1 upper_bounds_are_not_exact=1"
)
assert line_with("SCREEN_STRICTLY_LESS_WORK", screen) == (
    "SCREEN_STRICTLY_LESS_WORK=1 WIDER_SCAN=NOT_STARTED"
)
assert line_with("SCREEN_VERDICT", screen) in (
    "SCREEN_VERDICT=PASS_COST_AND_TIME STOP", "SCREEN_VERDICT=PASS_WORK_NOT_TIME STOP"
)
print("PASS: q8192 exact marks; frozen 64 rows; separate equality/negative controls; zero false negatives; strictly less benchmark work; no wider scan")
