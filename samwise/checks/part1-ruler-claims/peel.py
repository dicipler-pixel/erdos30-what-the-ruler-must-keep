import itertools
from collections import defaultdict
n=30
A=[0,1,3,8,19,23,29];B=[0,1,3,10,18,23,29]
def evs(S,mode,with15=True):
    out=[]
    if mode=="unsigned":
        c=defaultdict(list)
        for a,b in itertools.combinations(sorted(S),2):
            x=(b-a)%n; x=min(x,n-x); c[x].append((a,b))
        for d,ps in c.items():
            if len(ps)>1: out.append(frozenset(x for p in ps for x in p))
            elif 2*d==n and with15: out.append(frozenset(ps[0]))
    elif mode=="distinct":
        return list(set(evs(S,"unsigned",with15)))
    elif mode=="signed":
        c=defaultdict(list)
        for a in S:
            for b in S:
                if a!=b: c[(a-b)%n].append((a,b))
        for d,ps in c.items():
            if len(ps)>1: out.append(frozenset(x for p in ps for x in p))
    return out
def peel(S,mode,with15=True):
    e=evs(S,mode,with15); return len(e),sorted(sum(1 for s in e if m not in s) for m in S)
for mode in("unsigned","distinct","signed"):
    for w in(True,False):
        if mode=="signed" and not w: continue
        print(mode,"with15" if w else "no15"," A",peel(A,mode,w)," B",peel(B,mode,w))
# signed: which events contain both ends of 15-pair
print("15-pair A (8,23); B (3,18). signed events containing both: A",sum(1 for s in evs(A,'signed') if {8,23}<=s)," B",sum(1 for s in evs(B,'signed') if {3,18}<=s))
for name,S,p in(("A",A,(8,23)),("B",B,(3,18))):
    print(name,"unsigned events touching the 15-pair marks:",[sorted(s) for s in evs(S,'unsigned',False) if set(p)&s])
