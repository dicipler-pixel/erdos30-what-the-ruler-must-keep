#!/usr/bin/env python3
# SCRIPT: check_start_mutation.py -- rejection control for a wrong raw gap start.
from pathlib import Path
import verify_addresses as check

PACKAGE = Path(__file__).resolve().parent
BUILD = PACKAGE / '_build' / 'mutated-start' / 'data'
BUILD.mkdir(parents=True, exist_ok=True)
source = PACKAGE / 'data' / 'data_q32.txt'
fields = source.read_text().split()
assert fields[4] == '349'
first = check.load(32)
assert first[0] == 1057 and len(first[1]) == 33 and len(first[2]) == 90

fields[4] = '1'
target = BUILD.parent / 'data_q32.txt'
target.write_text(' '.join(fields) + '\n')
original_root = check.ROOT
check.ROOT = BUILD.parent
try:
    check.load(32)
except AssertionError as exc:
    assert exc.args[0][0:3] == (32, 1, 349), exc
    print('PASS: declared start 349 accepted and mutated start 1 rejected (computed start=349)')
else:
    raise AssertionError('the wrong raw start was silently accepted')
finally:
    check.ROOT = original_root
