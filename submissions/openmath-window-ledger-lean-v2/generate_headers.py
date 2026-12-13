# SCRIPT: generate_headers.py
"""Rebuild the header manifest from delivered and submitted modules."""
import hashlib
from pathlib import Path
import re

def digest(b):
    return hashlib.sha256(b).hexdigest()

def doc(s):
    m = re.search(rb'/-- The window set: .*? -/', s, flags=re.S)
    if not m: raise ValueError('TheoremD docstring not found')
    return m.group()

root = Path(__file__).resolve().parent
original = root.parent/'openmath-coordinator-window-ledger-review'/'lean'
modules = 'Bands Bridge Constants FlatSpectra Foundation K2 KillArithmetic LagDeficit SixPhase TheoremA TheoremD lemma2prime M4Check'.split()
if {f.stem for f in root.glob('*.lean')} != set(modules)|{'lakefile'}:
    raise ValueError('unexpected module set')
print('module\texact_line_1\tsource_sha256\tstaged_sha256\tsource_lines\tstaged_lines\tedit\treplacement_sha256')
for name in modules:
    filename=name+'.lean'
    old=(original/filename).read_bytes()
    new=(root/filename).read_bytes()
    header='-- SCRIPT: '+filename
    body=old
    kind, change='header','-'
    if name=='TheoremD':
        edit=doc(new)
        if b' -/' in edit[:-3] or b'-/' in edit[:-2] or b'/-' in edit[3:] or b'superset' not in edit:
            raise ValueError('expected a single corrective docstring')
        body=old.replace(doc(old),edit,1)
        kind,change='header+docstring',digest(edit)
    if new!=header.encode()+b'\n'+body:
        raise ValueError('unexpected non-header change in '+filename)
    print(name,header,digest(old),digest(new),old.count(b'\n'),new.count(b'\n'),kind,change,sep='\t')
