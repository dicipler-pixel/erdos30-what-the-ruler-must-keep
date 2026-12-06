from itertools import combinations
from collections import Counter

def diffs(A):
    return [b-a for a,b in combinations(A,2)]

def normalize(A):
    return tuple(x-A[0] for x in A)

def join(L,R,cap):
    h=diffs(L)+diffs(R)
    if len(h)!=len(set(h)):
        return []
    bad={d+l-r for d in h for l in L for r in R}
    return [L+tuple(t+r for r in R) for t in range(L[-1]+1,cap-R[-1]+1) if t not in bad]

def census(k,D):
    out=[]
    def visit(a,used):
        if len(a)==k-1:
            if len(used)==k*(k-1)//2:out.append(a+(D,))
            return
        for x in range(a[-1]+1,D-(k-2-len(a))):
            new=[x-y for y in a]+[D-x]
            if len(set(new))==len(new) and used.isdisjoint(new):
                visit(a+(x,),used.union(new))
    visit((0,),{D})
    return out

def shortest(L,R,cap):
    return next(iter(join(L,R,cap)),None)

def run():
    src=census(8,38);assert len(src)==182
    k=4
    B=[(s[:k],normalize(s[k:])) for s in src]
    # Compare every actual legal translation with a separately checked full distance census.
    checks=0
    for L,R in sorted(set((L,R) for L,_ in B for _,R in B)):
        filtered=join(L,R,40)
        literal=[]
        for t in range(L[-1]+1,40-R[-1]+1):
            x=L+tuple(t+b for b in R); d=diffs(x)
            if len(set(d))==len(d):literal.append(x)
            checks+=1
        assert filtered==literal
    print("median-split holdout at span 38 profiles",len(src),"exact join threshold comparisons",checks)
    found=donor_test(src)
    assert not found
    print("no both-locked donors at span 38")
    for span in range(39,43):
        others=census(8,span)
        print("trying span",span,"profiles",len(others))
        if donor_test(others):return
    raise AssertionError("no mixed donor fixture")

def donor_test(src):
    k=4
    B=[(s[:k],normalize(s[k:])) for s in src]
    locked=[i for i,(l,r) in enumerate(B) if not shortest(l,r,34)]
    for i in locked:
        L,oldR=B[i]
        for j in locked:
            oldL,R=B[j]
            w=shortest(L,R,34)
            if w is not None:
                assert w[-1]==34 and len(set(diffs(w)))==28
                print("left donor",src[i], "self best",shortest(L,oldR,src[i][-1]))
                print("right donor",src[j],"self best",shortest(oldL,R,src[j][-1]))
                print("new",w,"translation",w[k],"seam",w[k]-w[k-1])
                return True
    return False
if __name__=="__main__":run()
