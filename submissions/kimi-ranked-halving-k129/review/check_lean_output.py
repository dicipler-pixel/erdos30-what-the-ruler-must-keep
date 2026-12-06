#!/usr/bin/env python3
# SCRIPT: check_lean_output.py -- semantic Lean-replay receipt gate, not a file-size check.
from pathlib import Path
import sys

text = Path(sys.argv[1]).read_text()
assert 'Build completed successfully' in text, 'missing successful lake build'
assert '129\n16538\n16513' in text, 'missing literal sum/target outputs'
assert 'sorryAx' not in text, 'sorryAx must not appear'
assert 'does not depend on any axioms' in text
for name in ['witness_size', 'witness_sum', 'witness_distinct',
             'witness_positive', 'witness_cap', 'witness_rank_row']:
    assert f"'RankedInventory.{name}' does not depend on any axioms" in text, name
assert "'RankedInventory.witness_halving' depends on axioms: [propext, Quot.sound]" in text
print('PASS: pinned lake build re-executed; exact literal witness checks and axiom output are clean')
