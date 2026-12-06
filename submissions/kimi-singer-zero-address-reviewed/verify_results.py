# SCRIPT: verify_results.py -- exact readback of the two independently regenerated JSON receipts.
import json
from fractions import Fraction

with open('_build/census_m12.json') as f:
    census = json.load(f)
assert (census['q'], census['Gfull'], census['Goff'], census['G0'], census['nGfull']) == (4096, 112664, 99369, 112664, 1)
assert census['field'] == '1000000183'
with open('_build/forces_full_11.json') as f:
    forces = json.load(f)
num = Fraction(forces['meanL0'])
den = Fraction(forces['meanAddressGap'])
ratio = num / den
print('q=4096: Gfull=G0=112664, Goff=99369, one record class')
print(f'q=2048: mean ratio = {ratio.numerator}/{ratio.denominator} = {float(ratio):.10f}')
assert ratio.numerator == 186865155936963 and ratio.denominator == 93671434345282
print('PASS: finite exact claims; no asymptotic inference is made here')
