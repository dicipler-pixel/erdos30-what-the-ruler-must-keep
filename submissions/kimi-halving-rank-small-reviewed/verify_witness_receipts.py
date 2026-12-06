# SCRIPT: verify_witness_receipts.py -- independent raw-profile and exact-value read-back.
from pathlib import Path
from verify_independent import check_witness


def gaps_in(receipt):
    text = Path(receipt).read_text()
    assert 'witness_verified=1' in text
    for line in text.splitlines():
        if ' gaps=' in line:
            return [int(x) for x in line.split(' gaps=', 1)[1].split()]
    raise AssertionError(f'no raw gaps in {receipt}')

for k, M, total in [(33, 54, 1060), (65, 107, 4217)]:
    gaps = gaps_in(f'receipt_witness_k{k}.out')
    assert check_witness(gaps, k, M) == total
    print(f'k={k} M={M}: independently verified {len(gaps)} distinct raw gaps, sum={total}')

expected = {105: 4103, 106: 4154, 107: 4217}
for M, total in expected.items():
    line = f'k=65 M={M} status='
    text = Path('receipt_k65.out').read_text()
    match = next(x for x in text.splitlines() if x.startswith(line))
    assert f'value={total} target=4161' in match
print('k=65: all three exact maxima independently read from the completed DP receipt')
print('PASS: raw feasible witnesses and the infeasible-cap controls')
