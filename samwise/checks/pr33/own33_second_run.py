# samwise own method: events from raw pair-of-pairs, survivors after single deletion
from itertools import combinations
def evs(a,M,antipode=True):
    pairs=[(x,y) for x,y in combinations(a,2)]
    E=[]
    for (p,q) in pairs:
        d=q-p
        if antipode and 2*d==M: E.append({p,q})
    for (p,q),(r,s) in combinations(pairs,2):
        d1,d2=q-p,s-r
        if d1+d2==M and d1!=d2: E.append({p,q,r,s})
    return E
def sidon_cyc(b,M):
    D=[(x-y)%M for x in b for y in b if x!=y]; return len(D)==len(set(D))
def rho(a,M):
    for k in range(len(a)+1):
        for dl in combinations(a,k):
            if sidon_cyc([x for x in a if x not in dl],M): return k
for a in ([0,1,3,8,19,23,29],[0,1,3,10,18,23,29]):
    for ap in (True,False):
        E=evs(a,30,ap)
        left=sorted(sum(1 for e in E if m not in e) for m in a)
        print(a,'antipode' if ap else 'no-antipode',len(E),left)
    print(' rho',rho(a,30))
# census headline: rulers, cells, cases with conflicts
def rulers(N):
    out=[]
    def rec(a,D):
        out.append(tuple(a))
        for x in range(a[-1]+1,N):
            nd=[x-y for y in a]
            if any(d in D for d in nd): continue
            rec(a+[x],D|set(nd))
    rec([0],set()); return out
allr=set(); cells=0; conf=0; nocf_ok=True
for N in range(7,24):
    R=rulers(N); allr|=set(R)
    for M in range(N,2*N-2):
        cells+=1
        for a in R:
            if evs(list(a),M): conf+=1
            elif not sidon_cyc(a,M): nocf_ok=False
tot=sum(len(rulers(N)) for N in range(7,24))
print("rulers per-N",tot,"distinct",len(allr),'cells',cells,'conflict cases',conf,'no-conflict all Sidon',nocf_ok)
