import numpy as np, math, singer_windows as sw
# paper field: poly 0x8000027 (deg 27), generator 2
poly=0x8000027; deg=27; m=9; q=512; v=q*q+q+1
assert sw.ppow(2,(1<<27)-1,poly,deg)==1
sw_find=sw.find_primitive
orig=sw.find_primitive; sw.find_primitive=lambda d: poly
q_,v_,D=sw.singer_set(9); assert v_==v and sw.check_pds(D,v)
r=3196
for u in (515,1229):
    pts=np.sort((u*D)%v); gaps=np.diff(np.concatenate([pts,[pts[0]+v]]))
    i=int(gaps.argmax()); empty=int(np.maximum(gaps-r,0).sum())
    print('unit',u,'largest gap',int(gaps.max()),'empty window starts at r=3196:',empty,'gap start (anchor)',int(pts[i]))
