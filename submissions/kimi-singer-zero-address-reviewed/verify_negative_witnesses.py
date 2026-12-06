# SCRIPT: verify_negative_witnesses.py -- literal independent checks of raw failure witnesses.
import json

with open('review/negative_witnesses.json') as f:
    cases = json.load(f)
for case in cases:
    q, v = case['q'], case['v']
    marks = case['marks']
    assert len(marks) == q + 1 and v == q*q + q + 1 and len(set(marks)) == q + 1
    assert all((2*x) % v in marks for x in marks)
    differences = {(x-y) % v for x in marks for y in marks if x != y}
    assert len(differences) == v-1 and 0 not in differences
    ordered = sorted(marks)
    gaps = [(ordered[(i+1) % len(ordered)] - x) % v for i,x in enumerate(ordered)]
    G = max(gaps)
    L0 = next((L for x,L in zip(ordered,gaps) if x+L > v), 0)
    assert (G,L0) == (case['largest_gap'],case['through_zero_gap']) and G != L0
    print(f"q={q}: planar doubling-invariant raw marks, G={G}, L0={L0}; single-set claim REFUTED")
print('PASS: raw negative controls checked without the enumerator')
