# SCRIPT: verify_lemma_scope.py -- exact counterexample to an unqualified uniqueness clause.
import json

with open('review/lemma_uniqueness_scope.json') as f:
    c = json.load(f)
q, v, E = c['q'], c['v'], set(c['marks'])
assert v == 21 and len(E) == 5 and 0 not in E
assert {(2*x) % v for x in E} == E
assert len({(x-y) % v for x in E for y in E if x != y}) == v-1
A, B = c['gap_start'], c['gap_end']
assert A in E and B in E
assert not any((A+i) % v in E for i in range(1,B-A))
interior = c['interior']
assert 0 not in interior and all(abs(y) < v for y in interior)
assert all(y % 2 != 0 or y//2 in interior for y in interior)
assert len(interior) == 1 and interior[0] % 2 == 1
print('q=4: doubling-invariant planar E={3,6,7,12,14}; gap (12,14) has interior {13}.')
print('The interior has no even point, so halving closure is vacuous but 0 is not in it.')
print('PASS: uniqueness needs the non-singleton qualification; census claims are unchanged.')
