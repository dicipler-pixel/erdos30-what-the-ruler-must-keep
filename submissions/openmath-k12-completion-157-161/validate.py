#!/usr/bin/env python3
# SCRIPT: validate.py -- check five captured exhaustive results without starting another search.
"""Validate captured outputs and parameters against coordinator source records.

The five fresh outputs have already been produced by the packaged source. This
script deliberately does not re-enumerate them: the unverified final span is not run.
"""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'src/bindsearch.c'
assert hashlib.sha256(SRC.read_bytes()).hexdigest() == \
    'fa7d19e13292de2b1a3925a1181f8c8f77e01afc391a848fa6b56e76f75291e8'
assert hashlib.sha256((ROOT / 'src/ORIGINAL_RECEIPT.txt').read_bytes()).hexdigest() == \
    '28fe7ca6dcdc58f2e168470c45a6a7b4706e60d7ca05ce254b02688fe4e376e0'
verified = []
for span in range(157, 162):
    text = (ROOT / 'records' / f'span-{span}.txt').read_text()
    u = int(re.search(r'START u=(\d+)', text).group(1))
    assert (8*u*u - 8*u + 2)**2 <= 81*(span+1)**3 < (8*u*u + 8*u + 2)**2
    command = next(x for x in text.splitlines() if x.startswith('# command:'))
    assert command == f'# command: ./bindsearch 12 {span} {u-1} 1000000 1', command
    recorded = next(x for x in text.splitlines() if x.startswith('nodes='))
    fresh = (ROOT / 'receipts' / f'fresh-span-{span}.out').read_text()
    assert fresh == recorded + '\n', (span, fresh, recorded)
    assert 'sols=0 ' in fresh
    verified.append({'span':span, 'u':u, 'line':recorded, 'verified':True})
pending = ROOT / 'pending/span-162.txt'
assert pending.exists()
assert 'sols=0 ' in pending.read_text()
(Path('_build') / 'verified.json').write_text(json.dumps({
    'status': 'five completed exact matches; not a finished full completion',
    'verified': verified, 'unfinished': [162]
}, indent=2) + '\n')
for row in verified:
    print(f"VERIFIED span={row['span']}: {row['line']}")
print('UNFINISHED span=162: coordinator-reported only, no completed replay in this lane.')
print('PASS: five captured node-count lines match exactly; no remaining search was started.')
