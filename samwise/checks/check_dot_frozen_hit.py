#!/usr/bin/env python3
# SCRIPT: samwise independent recount of PR #4 (dot-frozen-hit-repair) census
# Own method: set-based backtracking enumeration; core = marks touching >= |P|-1 pairs of every repeated distance.
import sys, json
from collections import defaultdict
def rulers(D):
    out=[]
    def rec(marks, diffs):
        if len(marks)==7:
            out.append(marks+[D]); return  # D-m already in diffs for every m
        need=7-len(marks)
        for v in range(marks[-1]+1, D-need+1):
            nd={v-m for m in marks}
            if len(nd)!=len(marks) or nd & diffs or (D-v) in diffs or (D-v) in nd: continue
            rec(marks+[v], diffs|nd|{D-v})
    rec([0], set())
    return out
def reps(A):
    d=defaultdict(list)
    for a in range(len(A)):
        for b in range(a+1,len(A)): d[A[b]-A[a]].append((a,b))
    return [P for P in d.values() if len(P)>1]
def sidon(A):
    s=[A[b]-A[a] for a in range(len(A)) for b in range(a+1,len(A))]
    return len(set(s))==len(s)
def shifts(A, skip):
    for i in range(1,len(A)-1):
        if i==skip: continue
        for s in (-1,1):
            if A[i-1] < A[i]+s < A[i+1]:
                B=list(A); B[i]+=s; yield i,B
tot=defaultdict(int); per={}
for D in range(34,41):
    c=defaultdict(int); R=rulers(D); c['rulers']=len(R)
    for A in R:
        assert sidon(A)
        for i,B in shifts(A,-1):
            P=reps(B)
            if not P: c['alreadyValid']+=1; continue
            c['broken']+=1
            core={j for j in range(1,7) if j!=i and all(sum(j in p for p in Q)>=len(Q)-1 for Q in P)}
            legal=list(shifts(B,i)); c['moves']+=len(legal)
            good=[j for j,C in legal if sidon(C)]
            assert set(good)<=core, (A,B,good,core)
            if not core: c['emptyCore']+=1
            if good: c['repairable']+=1
            elif core: c['nonemptyButNoRepair']+=1
    per[D]=dict(c)
    for k,v in c.items(): tot[k]+=v
print(json.dumps({'by_span':per,'totals':dict(tot)}))
