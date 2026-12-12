# SCRIPT: extra.py
exec(open('try.py').read().replace('[1,2,3,5,10]','[5]'))
import itertools
for s in range(6,132):
 v=max(sum(-K[j-i] for i,j in itertools.combinations((0,a,b,s),2)) for a,b in itertools.combinations(range(1,s),2))
 globals().setdefault('best',{})[s]=v
for total in range(12,140):
 score=18*K[0]+2*sum(K[1:132])+2*max(best[i]+best[total-i] for i in best if total-i in best)+2*sum(sorted([max(0,x) for x in K[132:356-total]])[-34:])
 if score>=0 or total%10==0:print(total,score)
