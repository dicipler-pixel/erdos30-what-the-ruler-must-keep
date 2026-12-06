import itertools
from collections import Counter, defaultdict
n=30
A=[0,1,3,8,19,23,29];B=[0,1,3,10,18,23,29]
def events(S):
    # per unordered distance class d (1..15): pairs with cyclic dist d. collision if >=2 pairs, or d==n/2 (pair collides with itself on wrap)
    c=defaultdict(list)
    for a,b in itertools.combinations(sorted(S),2):
        x=(b-a)%n; x=min(x,n-x); c[x].append(frozenset((a,b)))
    ev=[]
    for d,ps in c.items():
        if len(ps)>1 or d==n//2: ev.append((d,ps))
    return ev
def hist(S,mode):
    ev=events(S); inc=Counter()
    if mode=="A_events_perdist":      # each distance class once
        sets=[frozenset().union(*ps) for d,ps in ev]; 
        for s in sets:
            for m in s: inc[m]+=1
        return len(sets),sorted(inc[m] for m in S)
    if mode=="B_distinct_marksets":
        sets=set(frozenset().union(*ps) for d,ps in ev)
        for s in sets:
            for m in s: inc[m]+=1
        return len(sets),sorted(inc[m] for m in S)
    if mode=="C_pairs_of_pairs_no15":
        sets=[frozenset().union(*ps) for d,ps in ev if d!=n//2]
        for s in sets:
            for m in s: inc[m]+=1
        return len(sets),sorted(inc[m] for m in S)
    if mode=="D_signed":  # ordered differences: each ordered-diff value with >=2 ordered pairs; event per (value) ; incidence marks
        od=defaultdict(list)
        for a in S:
            for b in S:
                if a!=b: od[(a-b)%n].append((a,b))
        evs=[ps for v,ps in od.items() if len(ps)>1]
        for ps in evs:
            for m in set(x for p in ps for x in p): inc[m]+=1
        return len(evs),sorted(inc[m] for m in S)
    if mode=="E_pairs_of_pairs":  # each colliding pair-of-pairs (combinations within class) once; self-collision at 15 counts one
        k=0
        for d,ps in ev:
            if d==n//2 and len(ps)==1: grp=[ps[0]]; 
            for combo in itertools.combinations(ps,2):
                k+=1
                for m in frozenset().union(*combo): inc[m]+=1
            if d==n//2 and len(ps)==1:
                k+=1
                for m in ps[0]: inc[m]+=1
        return k,sorted(inc[m] for m in S)
for name,S in(("A",A),("B",B)):
    print(name,[ (e[0],sorted(map(sorted,e[1]))) for e in events(S)])
    for m in ("A_events_perdist","B_distinct_marksets","C_pairs_of_pairs_no15","D_signed","E_pairs_of_pairs"):
        print("  ",m,hist(S,m))
