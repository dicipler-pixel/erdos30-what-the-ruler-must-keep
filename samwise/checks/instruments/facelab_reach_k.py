"""Independent recompute of Face Lab 'reach' columns for k=8 (rulers by span, reflections counted).
Moves: change at most m of the 7 non-anchored coordinates (marks 1..7; mark 7 is the right endpoint) by exactly +-1 each;
landing must be a legal Golomb ruler (strictly increasing, all distances distinct).
col A: span-s rulers with a path to a shorter ruler inside spans<=s; col B: same inside spans<=H(42); also direct (1-step) counts."""
import itertools, json, re, sys
sys.setrecursionlimit(10000)
def golomb(x): 
    d=[x[j]-x[i] for i in range(len(x)) for j in range(i+1,len(x))]; return len(d)==len(set(d))
def enum(k,Dmax):
    out=[]
    def rec(x,used):
        if len(x)==k: out.append(tuple(x)); return
        for y in range(x[-1]+1,Dmax+1):
            nd=[y-a for a in x]
            if any(d in used for d in nd): continue
            rec(x+[y],used|set(nd))
    rec([0],set()); return out
import sys
k=int(sys.argv[1]);H=int(sys.argv[2]);MI=int(sys.argv[3])
R=enum(k,H); S={r:r[-1] for r in R}; idx={r:i for i,r in enumerate(R)}
print('rulers',len(R))
def nbrs(r,m):
    res=set()
    for j in range(1,m+1):
        for cs in itertools.combinations(range(1,k),j):
            for sg in itertools.product((-1,1),repeat=j):
                y=list(r)
                for c,s in zip(cs,sg): y[c]+=s
                if all(y[i]<y[i+1] for i in range(k-1)) and y[0]==0 and y[-1]<=H and golomb(y): res.add(tuple(y))
    return res
data=json.load(open('/tmp/facelab_reach_%d.json'%k))
for m in (1,2,3):
    adj={r:nbrs(r,m) for r in R}
    def comp_count(cap):
        par=list(range(len(R)))
        def f(a):
            while par[a]!=a: par[a]=par[par[a]]; a=par[a]
            return a
        for r in R:
            if S[r]>cap: continue
            for n in adj[r]:
                if S[n]<=cap: par[f(idx[r])]=f(idx[n])
        # component min span
        mn={}
        for r in R:
            if S[r]>cap: continue
            c=f(idx[r]); mn[c]=min(mn.get(c,99),S[r])
        res={}
        for r in R:
            if S[r]>cap: continue
            res.setdefault(S[r],[0,0]); res[S[r]][1]+=1
            if mn[f(idx[r])]<S[r]: res[S[r]][0]+=1
        return res
    direct={}
    for r in R:
        direct.setdefault(S[r],[0,0]); direct[S[r]][1]+=1
        if any(S[n]<S[r] for n in adj[r]): direct[S[r]][0]+=1
    for s in range(min(r[-1] for r in R)+1,H+1):
        capown=comp_count(s).get(s,[0,0])[0]; capH=comp_count(H).get(s,[0,0])[0]
        tab=[t for t in data if t[0]==s][0][2][m-1]
        print(f'm<={m} span {s}: mine direct={direct[s][0]} pathcap_s={capown} pathcap_H={capH} | instrument {tab[:2]}')
