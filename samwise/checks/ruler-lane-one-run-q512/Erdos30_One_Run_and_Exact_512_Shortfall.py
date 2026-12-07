# SCRIPT: exact_shortfall.py
from collections import Counter
from itertools import combinations
import json

# Result A: a single-run witness, not a Golomb ruler: repeats above 63 are allowed.
marks=(0,61,96,97,105,115,120,127,148,152,154,165,168,194,256)
counts=Counter(b-a for a,b in combinations(marks,2))
assert len(marks)-1==14 and all(counts[i]==1 for i in range(1,64))
assert counts[64]==0
assert {i:c for i,c in counts.items() if c>1}=={91:2,97:2,104:2}
print("14 gaps, one run; every label through 63 once; 64 absent")
print("marks",*marks)

# Result B: exact integer optimality in the halving inventory model
# SUBJECT TO the rank table below, especially rank 14 <= 62.
# No planar realization is asserted. This script does not re-run the 13-gap
# exclusion at L=62 that provides the rank-14 bound.
# Let U be the sum of best weighted odd-root prefixes, with the constants
# for exact cardinality and required rank counts included. Exact loss from
# U equals the sum of per-chain losses and weighted rank surpluses.
# To reach sum 262572, the total allowed loss is at most 13.
# Check low-root choices with exact rank counts; after root 61, only the
# total size and the remaining loss budget matter. The witness attains
# 262571, exactly 86 below the required circumference.

M,K=829,513
rank=(1,2,4,7,10,14,19,22,29,38,46,48,61,62)
w={1:4,2:8,3:12,4:8,5:20,6:20,7:8,8:68,10:28,11:8,12:196,14:1039}
u=1423
MAX=262571
A=0x1fffffffffff7fffffff7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f777777777777777777777777777777777777555555555555557fffff7fff7777777777777777755555555555555555500000007ff7f5555555540000000000007dc00000000006900001940927
W=[i+1 for i in range(M) if A>>i&1];S=set(W)
assert len(W)==K and sum(W)==MAX and max(W)==M and all(x%2 or x//2 in S for x in W) and all(W[j]<=t for j,t in enumerate(rank))
def p(g):return 4*g-u+sum(v for j,v in w.items() if g<=rank[j-1])
U=K*u-sum(j*v for j,v in w.items())
options=[]
for r in range(1,M+1,2):
 chain=[];g=r
 while g<=M:chain.append(g);g*=2
 val=[sum(map(p,chain[:i])) for i in range(len(chain)+1)]
 top=max(val);U+=top
 options.append([(top-v,len(chain[:i]),tuple(sum(g<=t for g in chain[:i]) for t in rank)) for i,v in enumerate(val)])
B=U-4*(MAX+1);assert (U,B)==(1050301,13)
states={(0,0,(0,)*len(rank))}
high=0
for ri,opts in enumerate(options[:31]):
 allowed=[(a,b,c) for a,b,c in opts if a<=B]
 nxt=set()
 for loss,n,z in states:
  for a,b,c in allowed:
   if loss+a>B:continue
   total=tuple(x+y for x,y in zip(z,c))
   if any(w[j]*(total[j-1]-j)>B-loss-a for j in w):continue
   nxt.add((loss+a,n+b,total))
 states=nxt
 high=max(high,len(states))
pairs=set()
for loss,n,z in states:
 if all(q>=j for j,q in enumerate(z,1)):
  extra=sum(v*(z[j-1]-j) for j,v in w.items())
  if loss+extra<=B:pairs.add((loss+extra,n))
for opts in options[31:]:
 pairs={(loss+a,n+b) for loss,n in pairs for a,b,_ in opts if loss+a<=B and n+b<=K}
assert not any(n==K for _,n in pairs)
# Control: with the witness's own exact penalized loss, its selected prefixes must survive.
def state_of(S):
 loss=n=0;z=[0]*len(rank)
 for r,opts in zip(range(1,M+1,2),options):
  c=0
  while r*2**c in S:c+=1
  d,j,q=opts[c];loss+=d;n+=j;z=[a+b for a,b in zip(z,q)]
 return loss,n,z
loss,n,c=state_of(S)
assert loss>B and n==K and all(q>=j for j,q in enumerate(c,1))
print(json.dumps(dict(d=4,upper_numerator=U,reject_above_loss_budget=B,largest_dp_layer=high,final_states=len(pairs),witness_sum=sum(W),witness_actual_loss=loss,target=262657,shortfall=262657-MAX)))
