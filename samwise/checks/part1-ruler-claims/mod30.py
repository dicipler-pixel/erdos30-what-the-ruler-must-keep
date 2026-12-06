import itertools, math
from collections import Counter
def diffs_line(S):
    d={}
    for a,b in itertools.combinations(sorted(S),2): d.setdefault(b-a,[]).append((a,b))
    return d
def isgolomb(S): return all(len(v)==1 for v in diffs_line(S).values())
def cyc(S,n):
    d={}
    for a,b in itertools.combinations(sorted(S),2):
        x=(b-a)%n; x=min(x,n-x); d.setdefault(x,[]).append((a,b))
    return d
def sidon_mod(S,n):
    # Sidon mod n: all ordered differences a-b (a!=b) distinct mod n
    c=Counter((a-b)%n for a in S for b in S if a!=b); return max(c.values())<=1
def line(S): return isgolomb(S)
def repairs(S,n,k,test):
    return [set(D) for D in itertools.combinations(S,k) if test(set(S)-set(D))]
A=[0,1,3,8,19,23,29];B=[0,1,3,10,18,23,29]
n=30
for name,S in(("A",A),("B",B)):
    print(name,"line golomb",isgolomb(S),"span",max(S)-min(S),"sidon mod30 (ordered diffs)",sidon_mod(S,n))
    for interp,test in (("cyclic Sidon mod30",lambda T:sidon_mod(T,n)),("line Golomb (no wrap)",lambda T:isgolomb(T))):
        print(" ",interp,[ (k,len(repairs(S,n,k,test))) for k in range(0,5)], "k=2:",repairs(S,n,2,test)[:3])
    # collisions mod 30
    c=cyc(S,n)
    print("  cyclic collisions by distance:",{d:v for d,v in c.items() if len(v)>1})
    ordd={}
    for a in S:
        for b in S:
            if a!=b: ordd.setdefault((a-b)%n,[]).append((a,b))
    print("  ordered-diff collisions:",{d:v for d,v in ordd.items() if len(v)>1})
