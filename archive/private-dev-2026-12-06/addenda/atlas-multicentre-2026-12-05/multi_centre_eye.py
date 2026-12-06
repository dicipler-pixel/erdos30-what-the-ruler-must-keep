# SCRIPT: MULTI_CENTRE_EYE_02
# Fewest cyclic gaps <= L over all dilates of real Singer sets, divided by sqrt(L).
import json, math, os, numpy as np
here=os.path.dirname(os.path.abspath(__file__))
S=json.load(open(os.path.join(here,'..','atlas-two-scale-dot','singer_sets.json')))
for q in (16,32,64,128,256):
    x=S[str(q)];v=x['v'];D=np.array(x['D'],dtype=np.int64)
    Ls=sorted(set(int(round(q*f)) for f in (0.25,0.5,1,2,4,8))); mins={L:10**9 for L in Ls}
    for u in range(1,v):
        if math.gcd(u,v)!=1: continue
        gs=np.sort(np.diff(np.append(np.sort(u*D%v),np.sort(u*D%v)[0]+v)))
        for L in Ls: mins[L]=min(mins[L],int(np.searchsorted(gs,L,side='right')))
    print(q,[(L,mins[L],round(mins[L]/math.sqrt(L),2)) for L in Ls])
