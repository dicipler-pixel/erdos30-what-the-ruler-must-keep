import numpy as np, singer_windows as sw
q,v,D=sw.singer_set(10)
pts=np.sort((18079*D)%v); gaps=np.diff(np.concatenate([pts,[pts[0]+v]]))
print('q=1024 unit 18079: largest gap',int(gaps.max()),'; gap 11067 present:',bool((gaps==11067).any()),'; 2D==D mod v:',set((2*D)%v)==set(D))
r=22134//2
for G in (22134,11067):
    pass
