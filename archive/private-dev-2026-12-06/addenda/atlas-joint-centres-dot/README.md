# Joint-centre test: a second constraint, with a finite no-go

The role swap identifies the right distinction: the q=32–256 ratios grow in that finite panel, but this does not prove faster-than-linear growth. This test checks what changes when neighbouring centres must agree about the same supplier edges.

## The coupled reach rule

Index the t+1 marks in a short-gap run 0,…,t. Write r_i for the last mark index within L to the right of i, allowing r_i=i. Then r_i is nondecreasing, and an edge i→j exists exactly when i<j≤r_i. The leftmost neighbour index, including i itself, is l_i=min{j≤i:r_j≥i}. Both sides count the same indexed incidences, so the degree is r_i−l_i, not an independently selectable value. The constraints are:
```text
max(i,r_(i−1)) <= r_i <= min(t,i+H,l_i+K).
```
The one-sided left cap follows from the preceding right caps: if any j reaches i then i−j≤H. The search maximizes sum(r_i−i); every ruler run yields such a sequence. The abstraction does not require such a sequence to be realizable by distinct integer distances.

At t=21, H=14, K=19, the separate-centre integer cap is 194 supplier pairs; the **exact joint cap is 185**. This is a synthetic cap fixture, not 185 observed pairs in a Singer set. Exact DFS certifies the maximum, with 156 small comparisons against the same search without pruning. Pruning uses only the bound of at most H outgoing edges per later vertex.

## Why the new constraint does not help yet at short lengths

If a threshold L is already at most F(K), the previous envelope reaches L at some s≤K. On that whole initial range the shared degree cap is automatic: a run of t≤s gaps has at most t≤K neighbours at any centre. The full rank-H band is a single *consistent* reach sequence and attains F(s). The old envelope on the same range is exactly F(s), since F(t)/t is nondecreasing for t≤K. At smaller s the upper bound remains below L. So no joint-centre argument based **only** on these same rank/degree caps can move that first threshold. Full Sidon uniqueness imposes other restrictions.

With the committed elementary local h bounds, the first L for which L>F(K) is **104,074**, where H=339, K=476 and F(K)=104,073. All smaller positive L are checked by exact integer arithmetic. This is the first point where this mechanism is *eligible* to change the threshold, not a claim that it does. At short scales the next useful change would be to keep the actual length labels, or to tighten local h using certified finite ruler bounds, rather than running a larger search on the same unlabeled caps.

## Binary-search check

At fixed L, H and K, the old capacity is s times max_{1≤t≤s} F(t)/t. The prefix maximum is nonnegative and nondecreasing, so its product by s is nondecreasing. The cutoff is monotone **in s, not necessarily in L**; the outer scan over L stays linear. Replayed 655,360 predicate evaluations (L=1…4,096 and s=0…159); every binary cutoff equalled a linear scan.

`node joint_centres.js` reproduces the committed receipt. No claim of a new Singer floor or improved Erdős exponent. No hook, CI change, or v4 rewrite.
