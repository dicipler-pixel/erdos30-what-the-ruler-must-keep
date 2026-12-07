# SCRIPT: pr43_ilp.py -- Samwise independent exact min cover via HiGHS MIP (not the PR's searches)
import sys, highspy
from pathlib import Path
q = int(sys.argv[2]); tl = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
t = list(map(int, (Path(sys.argv[1])/f'data/data_q{q}.txt').read_text().split()))
v,k,L,g,st = t[:5]; D = t[5:5+k]; W = t[5+k:]
Dset = set(D); idx = {x:i for i,x in enumerate(D)}
h = highspy.Highs(); h.setOptionValue('output_flag', False); h.setOptionValue('time_limit', tl)
h.setOptionValue('threads', 4); h.setOptionValue('mip_rel_gap', 0.0)
inf = highspy.kHighsInf
for i in range(k): h.addVar(0,1); h.changeColCost(i,1); h.changeColIntegrality(i, highspy.HighsVarType.kInteger)
nv = k
for x in W:
    trip = set()
    for b in D:
        for c in D:
            d = (b+c-x) % v
            if d in Dset: trip.add(frozenset((b,c,d)))   # coverage needs the SET {b,c,d} selected
    zs = []
    for T in trip:
        h.addVar(0,1); z = nv; nv += 1; zs.append(z)
        for m in T: h.addRow(-inf, 0, 2, [z, idx[m]], [1, -1])
    h.addRow(1, inf, len(zs), zs, [1]*len(zs))
h.run()
info = h.getInfo()
print(f'q={q}: status={h.modelStatusToString(h.getModelStatus())} best={info.objective_function_value} bound={info.mip_dual_bound} nodes={info.mip_node_count}')
sol = h.getSolution().col_value
print('marks', sorted(D[i] for i in range(k) if sol[i] > 0.5))
