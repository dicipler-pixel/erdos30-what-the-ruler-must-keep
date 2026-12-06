# What the whole Atlas changes for Erdős #30

**Jeromie Beasley · follow-up to the ruler v4 review · 5 December 2026 Central time**

## Read scope and verdict

I worked through **B1–B212 and all 30 embedded entries** of the latest continuous mathematical edition I located. The source is [Continuous Operator-First Atlas v6, pinned Git snapshot](https://github.com/dicipler-pixel/light-ledger-lean/blob/0ab51ce28687fa3591106502cf3ce30f55983c06/results/atlas/operator_first_atlas_continuous_v6.html), 3,195,292 bytes, SHA-256 `7edcacbd1469c246f20f9f42061d44baaeada42c0b09f4169a12f320c312b023`. The 211 card bodies common to v5 and v6 agree; v6 adds B212. I matched every title in the existing card-by-card ledger to the pinned source, in order. I also inspected the separately saved 3D edition: it has the same shared equations, explanations, scope text and cross-reference text on the checked fields, but stops at B211. I found a later 3D handoff reference for B7–B9, not a newer mathematical card set. I did not independently audit every source physics paper or certify every figure. The reusable full coverage ledger is included below, not replaced by a shortlist.

**Yes, it helps twice.** B132 and B212 led to an optimal address-selection rule for a specific collision checker. B5, B104, B110 and B202 led to keeping the zero address in the larger Singer scan and explicitly checking the rival that drops that address. The two results are about different objects. Neither gives a new exponent.

## 1. The seam theorem: you only need to ask about half the pair addresses

**The rule.** Every pair of marks supplies a positive distance. Choose a fixed set of labelled pairs in advance; for each selected pair ask whether its distance occurs exactly once **among all pairs**. An address is the two rank indices of the marks, not the distance itself. This is the diagonal case of the old conditional-capacity rows: condition on the selected pair's length being d, then check the multiplicity of d in the full ruler. That condition is essential.

Split the ordered marks into a left block of floor(k/2) marks and a right block of ceil(k/2). Select every pair internal to either block. You can leave **every cross-block pair unselected**. Exactly
```text
C(k,2) - floor(k^2/4)
```
selected pairs suffice, and no smaller fixed selection works for this rule on all integer rulers of k marks at arbitrary spans.

**Sufficiency.** If one supplier of a repeated length is internal, the test catches it by definition. Otherwise the two suppliers both go across the seam. If their shared distance has endpoints a→c and b→d, with a<b in the left block, then c<d in the right block and c−a=d−b. Rearranging gives b−a=d−c. These two internal lengths repeat and are checked. Distinct equal-length cross pairs cannot share an endpoint. This is the actual seam mechanism: the collision you did not look at forces one you did.

**Optimality.** Draw an arrow i→j for every unselected pair, i<j. If two arrows form i→j→ℓ then the three marks can be placed in arithmetic progression, with all other distances unequal. To see the last part, work in the open cone of strictly increasing real coordinates subject to xᵢ+xℓ=2xⱼ. No other distinct-pair equality defines the same hyperplane: any proportional equality must have the same coefficient pattern on the same three indices. Remove the finitely many other walls, pick a rational point in the remaining relative-open set, and clear denominators. The progression's repeated length slips through, because both suppliers were unselected. Thus any complete selection leaves a directed graph with no directed path of length two. Every vertex of that graph is a source, sink, or isolated. There are at most |sources|·|sinks|≤floor(k²/4) unselected pairs. The balanced split attains the bound.

**Exact checks.** I enumerated all possible fixed probe masks for k=3,4,5,6 using the three- and four-mark collision patterns, and independently checked the balanced split against a direct distance census on **3,472** ordered integer profiles with fixed span 15 and k=3…7. All agree. At 14 marks it takes **42 selected addresses** rather than 91; at 16 marks **56** rather than 120. Checking the selected lengths against only the selected differences would be wrong. This is a theorem about the number of address probes needed by this model, not a claim that constructing the full distance counts takes half the time. It is not an optimality theorem at any fixed diameter.

**What it buys for the upper-side work.** In a probability mixture with one common nonnegative weight per candidate, a selected pair's diagonal row has coefficient multiplicity(d)−1≥0 on its own length fiber. If the rows for all selected pair lengths hold, each positive-weight candidate must pass all the selected tests. The balanced split then forces every positive-weight candidate itself to be Sidon. This cleanly separates the exact diagonal row bank from weaker models that pool or omit rows. In particular an all-pair diagonal bank is already complete; a midpoint condition cannot strengthen it. The older matched midpoint witness still has a job **against an incomplete bank**: the pair A=(0,2,6,8) and B=(0,1,5,8) share middle gap 4, their half-weight mixture passes the pooled distance capacities, and their doubled meeting places 8 and 6 separate them. I reran that control. It is not evidence of new eliminations in the full 14-mark model.

## 2. The zero address still wins, tested against every off-zero gap

The latest v4 review reached q=8,192. Here I rebuilt the q=16,384 trace-zero set over GF(2^42), using primitive polynomial `0x40000000099` (x^42+x^7+x^4+x^3+1) and generator x. Exact checks: generator order, all **16,385** marks, invariance under doubling, and all **268,451,840** directed nonzero differences exactly once.

| Reading | Result |
|---|---:|
| Modulus v | 268,451,841 |
| Units and quotient classes checked | 152,917,632 units; 1,820,448 classes under sign and doubling |
| Longest gap through zero | **571,140** at unit **9,824,945**, signed endpoints **−396,027 and +175,113** |
| Largest gap not containing zero anywhere in the family | **398,076** at unit **3,877,387**, endpoints **179,587,290 and 179,985,366** |
| Overall maximum / tied units | **571,140**, attained by exactly **84** units, all through zero |
| Linear cut construction | **16,385 marks in 267,880,702 sites**, about **17.9385** over the square root |

The off-zero maximum is not the second largest gap of a single winner; it is the largest of *all* non-wrapping gaps across the full finite family. The advantage of the zero address at this size is **173,064** sites. This is a scoped construction and an extension of the v4 table, not a novelty or global optimality claim about all rulers. It does not establish a growth law. The finite excess here is not an asymptotic refutation of either form of the conjecture. Background: [Singer's original construction](https://doi.org/10.1090/S0002-9947-1938-1501951-4) and [Carter–O’Bryant–Tao on the upper bound](https://arxiv.org/abs/2610.36207).

**How the Atlas actually changed the run.** I did not score an attractor or pick the phase that looked best. I maintained two addressed readings and asked what an incomplete record could prove. Bytes were projected in nested samples, in rank stride q/2 modulo q+1. For buckets of width 262,144, extrema of the occupied buckets capture every gap large enough to matter; within-bucket gaps are too small. Track the sample wrap gap A (which contains zero) and largest between-bucket nonwrap gap B. A can shrink only. An off-zero gap of the full set can come from **splitting either kind of sample gap**, so before full coverage it is bounded by max(A,B), not B alone. This is the breaker for a tempting wrong shortcut. Reject only when A is strictly below the anchored incumbent **and** max(A,B) is strictly below the off-zero incumbent. Preserve equality to count ties. Seed both thresholds with real witnesses and sort the full surviving lists to check the extrema.

The staged pass used **15,235,955,589** projections rather than **29,828,040,480** full-list projections, **48.9% fewer**, and sent 258 survivors to full sorting. These are operation counts for this run, not wall-clock speed or a predicted saving at larger sizes. The path from an Atlas intuition to a result is the elementary subset monotonicity proof; no optical or physical curve licenses the reject.

## 3. What to reuse and what to leave out

| Atlas cards | Transfer | Exact boundary |
|---|---|---|
| **B5, B22, B48, B133, B212** | Keep the seam and name actual suppliers on each side. This gave the balanced-split theorem. | Disjoint-copy budgets do not add for a joined ruler: two legal blocks can reuse a length. The seam proof uses differences, not a Schur complement, an impedance, or a new IQGT. |
| **B104, B110, B161, B202** | A certificate has to name both the observed record and what happens next. Here we used zero and nonzero addresses, and distinguished safe partial rejection from a surviving candidate. | A quiet snapshot or lack of a sampled event never proves permanent silence by itself. The partial-circle rule works because gap lengths shrink as marks are inserted, not because of a generic resolvent bound. |
| **B132, B169, B206** | Check what the readings can identify before improving precision. The probe theorem gives both sufficiency and an exact missing-probe breaker. The v4 same-magnitude Singer examples, and its finite-field single-coefficient collision, remain useful controls. | B206 says orientation survives *phase changes of the vertex representatives*. Conjugating the whole configuration actually conjugates the Bargmann invariant and reverses its phase. The two should not be called the same symmetry. |
| **B71, B97, B102, B174, B184, B197, B203** | Keep signed direction and a base address rather than using a symmetric total to infer a route. The wrap direction matters even when two dilates are mirror twins. | The Smith parameterization can display a ratio, not prove a distinct difference or turn a finite result into a noise law. B203's endpoint and path length are not interchangeable. |
| **B1, B23, B54, B60, B91, B208–B211** | Audit the equality conditions and the actual positivity license before making a bound stronger. | Relabelling a ruler scan “non-Hermitian” does not beat the Erdős–Turán Cauchy–Schwarz bound. The B91 semidefinite criterion needs the second diagonal condition on the boundary: diag(0,−1) is a counterexample to the displayed two conditions. No established ruler IQGT in this note; no substitute metric. |
| **B20, B59, B94, B212** | Keep proved identities, finite computation, and conjectured scaling separate. Freeze the test and the comparison before choosing a winner. | The 84 tied units are symmetry copies, not 84 independent experiments. An independent-noise square-root law cannot be inferred from overlapping windows or repeated dilates. |

The most useful next upper-side experiment is **not** another large average. Take a genuinely incomplete bank on a frozen near-optimal fiber, add only the internally addressed diagonal rows that the existing bank lacks, and measure which candidate atoms disappear. For a finite solver this is well defined; for the prize it still needs a reason these rows imply a **uniform** diameter gain. On the construction side the best next theorem target is to explain why the zero address beats the off-zero rival, not to extrapolate from another plot.

## Appendix A. Executed replay

```sh
python3 probes.py
g++ -std=c++17 -O3 next.cpp -o next
./next
```

The C++ reproduces the full frozen search and verifies the perfect differences. It uses a deterministic initial search over pentanomials and checks primitive order using exact modular multiplication. The small wrapper after it rebuilds the base mark list; the Python check re-sorts the two witnesses and pins the normalized linear record. None of this is a Lean certificate.


### probes.py

```python
from itertools import combinations
from collections import Counter

def probe_masks(k):
 edges=list(combinations(range(k),2));bit={e:1<<i for i,e in enumerate(edges)}
 triples=[bit[a,b]|bit[b,c] for a,b,c in combinations(range(k),3)]
 fours=[bit[a,b]|bit[c,d]|bit[a,c]|bit[b,d] for a,b,c,d in combinations(range(k),4)]
 # mask is the set of suppliers NOT inspected. A surviving collision needs all of its
 # licensed suppliers to be uninspected, including both tied differences of a 4-mark collision.
 good=[u for u in range(1<<len(edges)) if not any(u&w==w for w in triples+fours)]
 assert all(not any(u&w==w for w in fours) for u in range(1<<len(edges))
            if not any(u&w==w for w in triples))
 return len(edges)-max(u.bit_count() for u in good),sum(u.bit_count()==k*k//4 for u in good)

for k in range(3,7):
 m,w=probe_masks(k)
 assert m==k*(k-1)//2-k*k//4
 print(k,m,w)

checks=0
for k in range(3,8):
 m=k//2
 for X in combinations(range(1,15),k-2):
  a=(0,*X,15)
  d=Counter(a[j]-a[i] for i,j in combinations(range(k),2))
  baseline=max(d.values())==1
  split=all(d[a[j]-a[i]]==1 for i,j in combinations(range(k),2) if (i<m)==(j<m))
  assert baseline==split
  checks+=1
print('raw ordered rulers at fixed span 15:',checks)

A=(0,2,6,8); B=(0,1,5,8)
def counts(X):return Counter(y-x for x,y in combinations(X,2))
ca,cb=map(counts,(A,B))
assert A[2]-A[1]==B[2]-B[1]==4
assert A[2]+A[1]==8 and B[2]+B[1]==6
assert all(ca[d]+cb[d]<=2 for d in ca.keys()|cb.keys())
assert ca[2]==2 and max(cb.values())==1
print('matched midpoint demo preserved')
```

### next.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std; using U=uint64_t;
constexpr int Q=16384,V=Q*Q+Q+1,N=42; constexpr U ord=(1ull<<N)-1, bit=1ull<<N;
U step(U a,U f){a<<=1;return a&bit?a^f:a;}
U mul(U a,U b,U f){U c=0;for(;b;b>>=1,a=step(a,f))if(b&1)c^=a;return c;}
U power(U a,U b,U f){U c=1;for(;b;b>>=1,a=mul(a,a,f))if(b&1)c=mul(c,a,f);return c;}
bool primitive(U f){if(power(2,ord,f)!=1)return false; U n=ord;for(U d=2;d*d<=n;d+=(d==2?1:2))if(n%d==0){if(power(2,ord/d,f)==1)return false;while(n%d==0)n/=d;}return n==1||power(2,ord/n,f)!=1;}
struct Tbl{U v[6][256];Tbl(U a,U f){for(int k=0;k<6;k++)for(int j=0;j<256;j++)v[k][j]=mul(a,(U)j<<(8*k),f);}U operator()(U x)const{U y=0;for(int k=0;k<6;k++)y^=v[k][(x>>(8*k))&255];return y;}};
int main(){
 U f=0;for(int i=1;i<N&&!f;i++)for(int j=1;j<i&&!f;j++)for(int k=1;k<j&&!f;k++){U t=bit|(1ull<<i)|(1ull<<j)|(1ull<<k)|1;if(primitive(t))f=t;}
 assert(f);cerr<<"field "<<hex<<f<<dec<<endl;
 Tbl tw(power(2,Q,f),f),tz(power(2,U(Q)*Q,f),f);
 vector<int> D;for(int j=0;U(j)<V;j++){static U a=1,b=1,c=1;if(!(a^b^c))D.push_back(j);a=step(a,f);b=tw(b);c=tz(c);}
 assert(D.size()==Q+1&&D.front()>0);
 vector<bool> seen(V);for(int a:D)for(int b:D)if(a!=b){int d=a-b;if(d<0)d+=V;assert(!seen[d]);seen[d]=1;}
 assert(count(seen.begin(),seen.end(),true)==V-1);fill(seen.begin(),seen.end(),false);
 for(int d:D)assert(binary_search(D.begin(),D.end(),2*d%V));
 auto direct=[&](int u){vector<int> d;for(int a:D)d.push_back(U(a)*u%V);sort(d.begin(),d.end());int mx=0,lo=0,hi=0;for(int i=1;i<=Q;i++)if(d[i]-d[i-1]>mx){mx=d[i]-d[i-1];lo=d[i-1];hi=d[i];} return array<int,5>{V+d[0]-d.back(),mx,d.back()-V,d[0],lo};};
 int aBest=0,bBest=0,ua=0,ub=0,aLo=0,aHi=0,bLo=0;
 for(int u=1;u<=5500;u++)if(gcd(u,V)==1){auto r=direct(u);if(r[0]>aBest){aBest=r[0];ua=u;aLo=r[2];aHi=r[3];}if(r[1]>bBest){bBest=r[1];ub=u;bLo=r[4];}}
 cerr<<"seeds "<<aBest<<" "<<ua<<" "<<bBest<<" "<<ub<<endl;
 constexpr int shift=18,W=1<<shift,B=((V-1)>>shift)+1;assert(min(aBest,bBest)>=W);
 vector<int> marks;for(int i=0;i<=Q;i++)marks.push_back(D[U(i)*(Q/2)%(Q+1)]);
 const int stages[]={1024,2048,3072,4096,6144,8192,Q+1};
 U reps=0,units=0,projections=0,fin=0,at=0,bt=0;array<U,7> surv{};
 array<int,B> l,h;
 for(int u=1;u<V;u++)if(!seen[u]&&gcd(u,V)==1){
  int w=u,sz=0;do{if(!seen[w]){seen[w]=1;sz++;}if(!seen[V-w]){seen[V-w]=1;sz++;}w=2*w%V;}while(w!=u);reps++;units+=sz;
  l.fill(V);h.fill(-1);int prev=0;
  for(int s=0;s<7;s++){
   int t=stages[s];projections+=t-prev;
   for(int i=prev;i<t;i++){int x=U(u)*marks[i]%V, j=x>>shift;l[j]=min(l[j],x);h[j]=max(h[j],x);}prev=t;
   int first=-1,last=-1,off=0;
   for(int i=0;i<B;i++)if(h[i]>=0){if(first<0)first=l[i];else off=max(off,l[i]-last);last=h[i];}
   int anc=V+first-last;
   // A new off-anchor gap can be produced by splitting an anchored sample gap.
   if(anc<aBest && max(anc,off)<bBest)break;
   surv[s]++;
   if(t==Q+1){
    fin++; auto r=direct(u);assert(anc==r[0]);assert(off==r[1]||r[1]<W);
    if(anc>aBest){aBest=anc;ua=u;aLo=r[2];aHi=r[3];at=0;cerr<<"anchor "<<aBest<<" "<<ua<<endl;}
    if(off>bBest){bBest=off;ub=u;bLo=r[4];bt=0;cerr<<"off "<<bBest<<" "<<ub<<endl;}
    if(anc==aBest)at+=sz;
    if(off==bBest)bt+=sz;
   }
  }
  if(reps%400000==0)cerr<<"progress "<<reps<<" "<<projections<<endl;
 }
 cout<<"q "<<Q<<" modulus "<<V<<" reps "<<reps<<" units "<<units<<" projections "<<projections<<" full "<<reps*(Q+1)<<" finals "<<fin<<endl;
 cout<<"anchor "<<aBest<<" "<<ua<<" "<<aLo<<" "<<aHi<<" tied units "<<at<<endl;
 cout<<"off "<<bBest<<" "<<ub<<" "<<bLo<<" "<<bLo+bBest<<" tied units "<<bt<<endl;
 for(auto x:surv)cout<<x<<" ";cout<<endl;
}
```

### dump16384.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std; using U=uint64_t;
constexpr int Q=16384,V=Q*Q+Q+1,N=42; constexpr U ord=(1ull<<N)-1, bit=1ull<<N;
U step(U a,U f){a<<=1;return a&bit?a^f:a;}
U mul(U a,U b,U f){U c=0;for(;b;b>>=1,a=step(a,f))if(b&1)c^=a;return c;}
U power(U a,U b,U f){U c=1;for(;b;b>>=1,a=mul(a,a,f))if(b&1)c=mul(c,a,f);return c;}
bool primitive(U f){if(power(2,ord,f)!=1)return false; U n=ord;for(U d=2;d*d<=n;d+=(d==2?1:2))if(n%d==0){if(power(2,ord/d,f)==1)return false;while(n%d==0)n/=d;}return n==1||power(2,ord/n,f)!=1;}
struct Tbl{U v[6][256];Tbl(U a,U f){for(int k=0;k<6;k++)for(int j=0;j<256;j++)v[k][j]=mul(a,(U)j<<(8*k),f);}U operator()(U x)const{U y=0;for(int k=0;k<6;k++)y^=v[k][(x>>(8*k))&255];return y;}};

int main(){
 U f=0x40000000099ull;
 assert(primitive(f));
 Tbl tw(power(2,Q,f),f),tz(power(2,U(Q)*Q,f),f);
 U a=1,b=1,c=1;
 for(int j=0;j<V;j++){
   if(!(a^b^c))cout<<j<<'\n';
   a=step(a,f);b=tw(b);c=tz(c);
 }
}
```

### Witness replay and receipts

```sh
g++ -std=c++17 -O3 dump16384.cpp -o dump16384
./dump16384 > marks16384.txt
sha256sum marks16384.txt
python3 - <<'PY_WITNESS'
from hashlib import sha256
from math import gcd
D = list(map(int,open('marks16384.txt')))
v, r = 268451841, 158992
assert len(D)==16385
for u, expected in ((9824945,571140),(3877387,398076)):
    assert gcd(u,v)==1
    a=sorted(u*d%v for d in D)
    g=[y-x for x,y in zip(a,a[1:]+[a[0]+v])]
    G=max(g)
    assert G==expected
    i=g.index(G)
    b=sorted((x-a[(i+1)%len(a)])%v for x in a)
    raw=''.join(str(x)+chr(10) for x in b).encode()
    print(u,G,g[-1],max(g[:-1]),sorted(g,reverse=True)[:6],
          sum(max(0,x-r) for x in g),b[-1]+1,sha256(raw).hexdigest())
PY_WITNESS
```

The columns after the unit are largest, wrap and nonwrap gaps, the six longest gaps, empty starts at r=158,992, interval site count, and SHA-256 of the cut marks (one decimal integer and newline per line). These give a replayable record rather than a rendered image of the ruler.

```text
q 16384 modulus 268451841 reps 1820448 units 152917632 projections 15235955589 full 29828040480 finals 258
anchor 571140 9824945 -396027 175113 tied units 84
off 398076 3877387 179587290 179985366 tied units 84
1820448 1820448 1820448 1820394 1212588 191365 258 
36a6827abc9fc02049edaa80839d1251f91eacb3158a973e81692c4a16db9824  marks16384.txt
9824945 571140 571140 285570 [571140, 285570, 173155, 168346, 150242, 142785] 562243 267880702 77f9207d318b79d6e53b2bcd0c19f397be28b6a7dc82306072d9faa7225e8af2
3877387 398076 131590 398076 [398076, 227486, 199038, 174342, 170789, 150662] 374771 268053766 1a183701cf182513b840ba5e4fb44b242542e25023d0acff2a46bcbbc5a5f216
```

## Appendix B. The full matched card ledger

Below is the retained December 1 v6 working ledger. All **212 titles** match the pinned source in order and the **30 embedded entries** are present. The old finite-fiber receipts and suggested tickets are historical, not fresh runs on this follow-up. The fresh results and transfer corrections are in §§1–3 above.

# Erdős #30 | Atlas coverage and assumption audit

**Baseline:** Jeromie Beasley’s *Continuous Operator-First Atlas* v6, 3,195,292 bytes, SHA-256 `7edcacbd1469c246f20f9f42061d44baaeada42c0b09f4169a12f320c312b023`, recovered and verified from the November 30 pinned source archive (private source locator omitted from this commit), commit `0ab51ce28687fa3591106502cf3ce30f55983c06`, path `results/atlas/operator_first_atlas_continuous_v6.html`. This is the latest continuous edition located. It adds B212; all B1–B211 card bodies are byte-identical to v5. Coverage: 212/212 bridge cards and all 30 embedded extension entries. The individual B1–B211 readings from the November 29 ledger are retained, matched against the exact source titles and scope lines, and indexed by where they can be used. The B212 reading, embedded extensions and tests below are additional. Grades are the **Atlas’s labels**, not an independent certification of its physics.

**Transfer rule:** start from raw ordered marks, signed direction where it matters, and actual pair addresses. A geometric or physical identity supplies a question, not a ruler premise. There is no established ruler projector/IQGT construction in this audit; no substitute tensor or metric is used. The tests below are exact discrete combinatorics and do not transfer a physical Snell, Smith, or spectral rule.

## Read this before relying on the Cycle 13 result

The claim is only one normalized central fiber: `x0=0, (x4,x5,x6)=(27,30,50), x11=84` (zero-based ranks). It does not cover every 12-mark ruler at diameter 84, the larger GAP-08 draw, or the prize exponent.

1. **Coverage.** The remaining marks range over C(26,3) × C(33,4) = 106,392,000 increasing coordinate choices. The filter forbids a repeat only when the distance, in 1…42, is pinned by one of two declared windows with endpoints or by an endpoint-to-rank-2…9 pair. A genuine Sidon ruler cannot trigger that filter. The independent enumerator uses explicit index lists and reproduces all 69 binary records byte for byte.
2. **Validity of the rows.** In a group sharing the *same complete fixed window*, the coefficient for a candidate at distance d is its full multiplicity minus one. A genuine ruler contributes ≤0 pointwise. Nonnegative weights preserve that inequality. Equivalently, if a genuine candidate existed, unit weight on it alone would have to survive. Do not assume windows are independent or give them separate weights: the same weights occur in every row.
3. **Independent removal.** Zero-supplier removal reduces 69 to 24 in rounds of 41 and 4. In either of the reported windows, the full two rows at d=5 and d=1, with multipliers (1,1), give a nonnegative coefficient vector positive on 20 of the 24 candidates. On the original three named atoms the coefficient combination is a+2b+c. The other four vanish in one further zero-supplier round. Thus the result does not depend on the original singleton-closure algorithm. The two windows each work; use either separately, not as two independent claims of whole-cell coverage.
4. **Real checker flaw, fixed in the independent replay.** The old Python checker printed final counts but did not assert that they were zero. It also accepted modified JSON display metadata for the central triple, scan count and displayed counts without complaint. This did not invalidate the genuine run. The separate checker derives the window keys from raw inputs, validates frozen coordinates and binary SHA-256, and fails if either checked route does not finish at zero. The originals remain archived.
5. **What actually transferred from 13 marks.** Cycle 12 used 2a+c≤b and 2b≤a+c at distances 5 and 18. Cycle 13 uses 2a+2c≤b and 3b≤a+c at distances 5 and 1. The one-supplier versus two-supplier pattern and (1,1) multipliers transferred. The coefficients, distances, windows and rule for finding them did not.
6. **Formal boundary.** The verified replay is not a Lean proof. First formalize the nonnegative-row/positive-coefficient rule. Then bind the finite coverage certificate to the exact enumeration and the rule’s hypotheses. An inequality proved in Lean with the rows assumed would not verify row construction or coverage.

Replay using the two adjacent audit files:
```sh
g++ -O3 -std=c++20 cycle13_independent.cpp -o cycle13_independent
./cycle13_independent > alt.bin
python3 cycle13_assert_certificate.py
```

Expected binary SHA-256: `80087ddcfb34f6adc009a771c9fcfbd4efa1b7c526dc37de49a7cd10f42d36`. Expected per-window output: direct removals 20, pure follow-up [4]. Original Cycle 13 report (private source locator omitted from this commit).

## Three next tickets, not a new swarm

**A. Meeting place versus travel time (B5, B71, B105, B108, B132, B202, B206).** New exact counterexample to redundancy *against the same rank-gap event alone*. Take A=(0,2,6,8) and B=(0,1,5,8), half weight each. The two middle marks have gap 4 in both. A repeats distances 2 and 6 twice; B uses neither and is a valid ruler. All pooled gap-conditioned distance multiplicities are ≤1, including distance 8. The doubled midpoints are 8 and 6, so conditioning on 8 isolates A; its distance-2 row has average 2 and fails. This is a witness against one older grouping, not against the full current row bank. General soundness is pointwise on every valid ruler. Next: freeze one rank pair on a **still-feasible** exact baseline; record a rational old-feasible/new-infeasible distribution, or an exact nonnegative combination implying the new row. A numerical solver can nominate one; it cannot certify it. Do not use the already closed Cycle 13 fiber to claim new eliminations.

**B. Shared-middle S8 (B5, B46, B48, B133, B144, B159, B194).** Distinct distances inject the union of actual mark pairs into the union of their row intervals. Blocks may share a vertex/block, but count identical mark pairs once. In three ordered disjoint blocks U&lt;V&lt;W the rows U×V and V×W share V but have disjoint pair addresses. Test that case separately from four-distinct-endpoint collisions. The team already has a saturated shared-middle example in the S8/S9 control addendum (private source locator omitted from this commit), so do not claim universal strict slack. Seek which extra constraint prevents saturation over growing sizes, or record a no-go.

**C. S9 and proof transfer (B1, B3, B15, B18, B43, B73, B118, B131, B141, B208–B211).** State both sides of the *same* energy inequality with one Sidon budget per nonzero lag across all label pairs. Preserve the fixed-width loss and no-retuning rule in the frozen box note (private source locator omitted from this commit). An improvement on a shuffle, a finite coefficient, and a uniform exponent are different claims. Freeze the new premise and its error terms before tuning. If only raw distance-sum constraints are used, equally spaced fake rulers are a required adversarial control; a useful new premise must show exactly which of those fake rulers it excludes and why real rulers satisfy it.


### What the new B212 adds, and the premise to check

**Copies are not independent blocks.** For L=(0,2) and R=(6,8), each block alone is Sidon, but their internal distance 2 is used twice and the cross distance 6 is also used twice. The exact union ledger needs all three terms and a single capacity of one per distance. This is the order-of-composition checkpoint for #30, not a transfer of the direct-sum/tensor/wreath formulas. The report must declare whether it combines rows, joins actual blocks, or combines statistical samples. These are different operations.

**The square-root record claim needs a null law.** With N copies of the same binary outcome, the deviation of the sum from its mean is N/2, not order √N. The card is a useful warning to report record size and deviations together; it does not license that envelope for overlapping ruler windows, reflections, or related construction families. For those, report a matched exchangeability assumption and justify it, or use exact finite bounds. Likewise noncommutation is an action to check, not a consequence merely of labels saying two copies are isomorphic.

The record for any ticket must contain the exact question, source card IDs, frozen comparator and inputs, one named checker, and a precise outcome or kill condition. Retain every rejected lead so a fresh worker does not rediscover it. No team dispatch or release is part of this audit.

## All 212 cards, in source order

Every entry includes a card-specific reading, the target lane or non-transfer call, and the source’s scope. A lane is a filing suggestion, not a claim that the instrument works. Unassigned cards are filed as assumption or control design notes, not dropped.


### Cards B1–B25

**B1 | Curvature cannot exceed what the metric affords.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A budget only has force where the pairing is positive. In the new target, check what certifies the budget before looking for saturation.  
**Source scope:** Drop self-adjointness and the guarantee goes: B23 and B54 measure where, and B91 finds the locus. Equality is a separate question (B60).

- **Embedded I01 | The curvature deficit measures departure from a complex line:** For X≠0, c=Tr(YX†)/‖X‖² and D=‖X‖²‖Y−cX‖². The nonnegative deficit D=gVVgWW−gVW²−Ω²/4 vanishes exactly on the complex line. This is more informative than the inequality alone. **Transfer check:** Track the actual equality residual, not just inequality slack. On S8 only an equality characterization for the combinatorial count is useful; the IQGT complex-line condition cannot be borrowed.
- **Embedded I06 | A scalar curvature trace drops matrix information:** For rank k>1, Ω is the trace of the non-abelian curvature; the scalar trace does not retain its traceless sector or matrix holonomy. Retain matrix-valued projector curvature and a frame/connection when those are required. Do not interpret scalar trace loss as proof that all projector data lose the non-abelian sector. **Transfer check:** Record both mark-pair addresses and the event in which they compete. A trace or histogram can count a defect without locating its suppliers.

**B2 | Normality is exactly commutation.**  
Atlas grade: theorem. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** A familiar scalar has an exact algebraic cause, but that cause does not predict its dynamics. Do not rebrand the parked Q test.  
**Source scope:** The identity measures non-normality; how much transient growth it buys depends also on the spectrum (B44).


**B3 | Rigidity diverges as the fourth power.**  
Atlas grade: measured. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** The exponent comes from two operations: the fold hides a square, then the inverse quantity squares it again. Derive the observable's exponent before fitting it.  
**Source scope:** At a fold the same law reads as a Whitney normal form (B179); on the three-body sphere it is the exact sec⁴ϑ.


**B4 | One metric, or five coincidences.**  
Atlas grade: conjecture. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** The real projector identity and the proposed unifying geometry are different claims. Treat a beautiful coincidence as a candidate, not a bridge already built.  
**Source scope:** The identity on the right is a theorem; the identification of the two squares is the open conjecture.


**B5 | Without a boundary there is no list to count.**  
Atlas grade: reading. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The cut creates the question; the intact system has no mixed-channel census. Choose a ruler cut for the ambiguities it makes visible.  
**Source scope:** The rhyme with boundary charge is a reading; the count itself is computed (B141 for its area law).


**B6 | Entropy is membership ambiguity, counted.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Entropy adds because the Gaussian reduction factorizes; without factorization a list of populations is not the joint record.  
**Source scope:** For interacting states the reduced density matrix does not factorize and the formula is not exact.

- **Embedded X08 | Entropy misses the signed Schur offset:** For a fermionic correlation matrix, keep the declared Schur construction and signed boundary log-odds. C and I−C share entropy while the signed offset changes sign (reported example ±0.417419). Use the scalar only with its correlation and coupling record. **Transfer check:** Try matched equal-count snapshots with distinct signed supplier balances. Separate missing from overused distances before taking magnitudes.

**B7 | Unit-circle roots are where the integer may step.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The root is a gate a step can pass through, not the step itself. A possible collision and an actual collision need separate labels.  
**Source scope:** A root on the circle permits a step; it does not force one.

- **Embedded X05 | Wall parity has a representation window:** Keep root multiplicity, signature jump, phase interval and mirror convention. Half-jump parity follows the stated regular wall hypotheses. The thin census signature is blind to 2,525 groups; a fuller signature separates one declared pair in a bounded phase window. **Transfer check:** Keep collision multiplicities and endpoint order distinct. A modular or parity scan can propose a collision witness, not clear unreplayed ordinary differences.

**B8 | A spectral question becomes a lattice question.**  
Atlas grade: measured. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** Recast the readout as a nearest-point task instead of carrying the operator. This is a model for a change of representation, not a lattice claim about Sidon sets.  
**Source scope:** The arc coordinates (α, β) = (θ, φ)/2π are this rebuild’s; the source used its own normalization.


**B9 | Around a defect, the winding is what survives.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A loop retains winding while local phases change. Look for a report changed by order but unchanged by relabelling, rather than importing Berry phase.  
**Source scope:** The winding is defined up to gauge; its value on a closed loop is not.


**B10 | Memory is stored in the moduli space.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The older record is retrieved at a special limit of the larger object. Retain the old instrument as one slice of the new one.  
**Source scope:** At u = 0 the representation is reducible; the identity is the reducible end of the curve.


**B11 | Volume is a sum of dilogarithms.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** An additive global total can depend on a specific local decomposition. A bounded relation search is not proof of independence.  
**Source scope:** Absence of a relation is checked up to a coefficient bound, not proved.


**B12 | Entropy production is exported misalignment.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The dissipated quantity is exact algebra within its flow. A fall in a score does not entitle us to name a physical process, or to claim a ruler bound.  
**Source scope:** The reading as thermodynamic entropy production is an interpretation of the dissipation rate; the identity itself is algebra.


**B13 | Going around swaps the pair; twice restores it.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Unlabelled endpoints agree while a continued branch swaps. When following a candidate through successive cuts, preserve its identity.  
**Source scope:** The labels are permuted; symmetric functions of the pair are not.


**B14 | The budget is written on horizons.**  
Atlas grade: reading. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** This separates a boundary estimate from a bulk estimate. Use that distinction as a question, not the astrophysical numbers as combinatorial evidence.  
**Source scope:** The magnitudes are standard; reading them as a channel census is the interpretation.


**B15 | More does not buy proportionally more.**  
Atlas grade: measured. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** Local metric equivalence can coexist with different global behavior. A good short-range probe does not license a global count.  
**Source scope:** The comparison with human colour perception is a cited analogy.


**B16 | A direction costs one channel.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** What counts as distinct is determined by the resolution convention. A clock bucket should declare its resolution, not disguise it as intrinsic.  
**Source scope:** Exact form 2 log(1/sin δ); the logarithm is leading order.


**B17 | Overflow builds the wall it overflows.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Overflow can mean lost labels rather than lost subspace. Track which candidate distinctions a compressed ledger merges.  
**Source scope:** The 0.992 concentration is the source’s finite prescribed-field model, not a self-consistent optical wall.


**B18 | A capped capacity forces full dimension.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A dimension bound needs a uniform terminal capacity and a proved concentration alternative. No such premise for rulers is supplied by this card.  
**Source scope:** The concentration alternative (Proposition 5.1) is a structural hypothesis; three dimensions close it by Wang–Zahl, cited.


**B19 | The wall stiffens as fast as it is stressed.**  
Atlas grade: theorem. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** A scale factor can cancel from both sides of the gate. Compare relative sensitivity before multiplying another row by a bigger weight.  
**Source scope:** At finite g the source finds a small square-root correction; a product gate would scale as 1/g.


**B20 | Some questions are closed to their own instrument.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Repeated scans do not cure non-identifiability. This is a reason to change the view, not run the same score on another thousand examples.  
**Source scope:** The theorem is the scale invariance; the near-collinearity is measured on this model.


**B21 | The census is the third face.**  
Atlas grade: conjecture. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The two-qubit identity does not identify the census in a different model. Before counting a third component, say what it is.  
**Source scope:** The triality is a theorem for two-qubit pure states; the identification of E with the census, and the rank 15 vs 20 measurement, are the source’s.


**B22 | Leakage out of a channel is the capacity.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A directed outflow is an ordered matrix element. Keep source and destination of a return distinct.  
**Source scope:** For non-Hermitian E the order matters: Tr(Π E Q E†) is a different number.

- **Embedded X02 | Absorption reads the quantum metric:** For a ground-state spectral model, g e = (1/π)∫₀ ∞ Im α e (x+i0)/x² dx. Retain dipole strengths, full positive-frequency support and conventions. Finite probe samples do not replace the integral; infrared convergence matters. **Transfer check:** Calibrate coverage against all exact differences in the declared range; a finite probe does not license missing short distances. No optical sum rule is transferred.

**B23 | The bound breaks at any non-Hermiticity.**  
Atlas grade: measured. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** The original bound loses its license off the Hermitian locus, with the two-band settings especially fragile. Check an analogue before claiming any inherited inequality.  
**Source scope:** With more than two bands the Hermitian bound has slack, and the violation waits for the licence wall of B91.

- **Embedded I05 | Retarded response is not a Hermitian tangent:** Adding iη to denominators regularizes a response weight to 1/(Δ²+η²), but the resulting Vη is not a self-adjoint projector tangent. Keep response and geometric interpretations distinct. The regulator-to-zero error is O(η²) at fixed open gap. **Transfer check:** A regularized solver or FFT can nominate rows; it cannot reject a candidate. A reject must survive exact integer or rational replay at the same constraints.

**B24 | The gaps cancel in the ledger.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The denominators identify the instrument: a log-determinant uses product weights here. Do not infer sensitivity merely because a gap appears nearby.  
**Source scope:** Inverse-square gaps are not wrong; they belong to a different object (B25).


**B25 | The gaps belong to the susceptibility.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Small spectral gaps matter to the motion of eigenvectors, not to every observable. For a ruler, ask what actually moves under a one-mark edit.  
**Source scope:** At an exact degeneracy χ is undefined; the ledger (B24) and the block projector survive.

- **Embedded X02 | Absorption reads the quantum metric:** For a ground-state spectral model, g e = (1/π)∫₀ ∞ Im α e (x+i0)/x² dx. Retain dipole strengths, full positive-frequency support and conventions. Finite probe samples do not replace the integral; infrared convergence matters. **Transfer check:** Calibrate coverage against all exact differences in the declared range; a finite probe does not license missing short distances. No optical sum rule is transferred.


### Cards B26–B50

**B26 | Coalescence alone is not enough.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Equal values alone do not diagnose defectiveness. A repeated distance serves the target, but coincidence of summary statistics does not diagnose the candidate.  
**Source scope:** At an ordinary (diabolical) crossing κ stays bounded and the gap closes linearly (B70).


**B27 | Turning costs, and the geometry says how much.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The length/energy comparison needs the declared friction metric and slow driving. No free transport cost for a discrete edit.  
**Source scope:** The identification of g with the transport metric of the occupied subspace is the atlas’s; here g is the friction of a dragged trap.

- **Embedded X04 | Cancellation is not removed path work:** For signed rᵢ, Lrec=2Σ|rᵢ| and Dend=2|Σrᵢ| differ by 4min(R₊,R₋). A work bound needs a specified lift, metric lower bound and nonzero bath friction; it does not follow from endpoint ratios alone. **Transfer check:** Keep signed increments alongside unsigned total and final displacement. Use endpoint-preserving reordered gaps as a negative control, since reversal alone may only relabel.
- **Embedded I02 | Turning costs only through a declared bath:** At zero temperature, ζrot=Σwₙgₙ with wₙ=2c(Δₙ)Δₙ. The leading slow-driving work obeys Wex≥wmin L²/T when a uniform positive wmin exists. Keep temperature, relaxation and approximation order; geometric speed alone supplies no universal entropy-production coefficient. **Transfer check:** Do not assign a computational or physical cost from geometry alone. Measure actual passes; keep the cap and machine fixed across competing readers.

**B28 | It does not need pure states.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Mixed inputs can still give a Gram argument if its construction is explicit. Near a rank change check solvability, not just formal notation.  
**Source scope:** At rank changes the SLD can fail to exist; B112 says when.


**B29 | The coefficients meet the classical ones.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Known sphere coefficients make a calibration standard. A new ruler reader should reproduce a case we can count exactly before novel claims.  
**Source scope:** The reduction of the operator-derived coefficients is the source’s theorem; the classical coefficients are verified here.


**B30 | Refraction is kinematics, not force.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The conserved tangential momentum comes from a symmetry of the Lagrangian. No Snell law until a discrete symmetry and conserved quantity are actually established.  
**Source scope:** Past the critical angle the law has no real solution and the path is returned (B39).


**B31 | Change has only one place to go.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Off-diagonal change is forced by the projector constraint; orthogonality is what makes the norm comparison. Separate the allowed edits from their Euclidean proxy.  
**Source scope:** For an oblique projector the two blocks are no longer orthogonal and the norm identity fails.

- **Embedded I08 | Redistribution is a gradient with a fixed normalization:** F=[[A,P],P] is the cross-gap component. With g=½Tr(VW), F is grad[½Tr(AP)] and 2F is grad[Tr(AP)]. The double-bracket flow preserves projector rank, but invariant initial subspaces can be stationary away from the top-k optimum; convergence requires its attraction-basin hypotheses. **Transfer check:** Show a proposed update preserves the frozen pool and truth of the constraints. A stationary ranking is not a certificate of optimality.

**B32 | The two-band case sits hard against the bound.**  
Atlas grade: theorem. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** Two-band equality is a calibration corner. Exactness at the smallest dimension is not a reason to expect exactness at 15 marks.  
**Source scope:** Three or more bands generically leave slack; symmetry can still force equality (B60).


**B33 | It returns a measured topological number.**  
Atlas grade: measured. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A discrete integral can approach a topological integer while a particular reported data result remains unreproduced. Log these as different checks.  
**Source scope:** The −0.99931 is the source’s, on data not reproduced here.


**B34 | A shape space carries a state-space metric.**  
Atlas grade: derived. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The half-sphere distance is solid in the qubit model; the four-body identification is not established by that control.  
**Source scope:** The radius-½ check is a control on the solvable two-level case, not a verification of the four-body identification.


**B35 | Phase crosses what amplitude cannot.**  
Atlas grade: measured. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A block survives where individual eigenvectors are unstable. Pool indistinguishable candidates only if the pooled quantity is sufficient for the next step.  
**Source scope:** If the contour also encloses the branch point of the logarithm, the ledger fails, for exactly that reason.

- **Embedded X06 | A trace drops Jordan data that an operator retains:** For J=λI+N, N²=0, f(J)=f(λ)I+f′(λ)N. Its trace erases the nilpotent part. Preserve the cluster projector, nilpotent block and branch of f when the operator response is needed. **Transfer check:** Compare a full addressed record against its trace-like census on the same pair of candidates. Require a separating exact next response; no Jordan theorem is imported.

**B36 | One fold, read three ways.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Changing from a squared coordinate to its lift can make a chart singularity regular. Ask whether an apparent obstruction is instrumental before pruning.  
**Source scope:** At the collinear stratum w₂ = w₃ = 0, where rotations about the common line act trivially: a genuine singular stratum.


**B37 | A finite count makes it finite.**  
Atlas grade: theorem. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** Finite rank is the actual trace-class reason. Neither a physical count nor a finite benchmark gives a theorem at arbitrary size.  
**Source scope:** The identification of the result with Λ is a hypothesis of the source; the trace-class statement is elementary.


**B38 | Stress relaxes without touching the spectrum.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Relaxation changes the geometry at fixed spectrum. Matching a final spectrum or final ruler histogram need not match an intermediate route.  
**Source scope:** The isospectrality is exact; convergence to a normal limit is the generic case, cited.


**B39 | Past the critical angle nothing gets through.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A real branch can end under an exact gate, but the stated optical model allows finite-layer tunnelling. A near miss is not an exact exclusion.  
**Source scope:** Below the critical angle the path crosses (B30); for a wave, a thin layer allows tunnelling with the decay shown.


**B40 | A prediction placed on the resolution floor.**  
Atlas grade: measured. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A predicted size near a resolution floor needs a calibration sweep. Declare the instrument floor before interpreting a weak separation.  
**Source scope:** Two-dimensional slice at one wavenumber; the quench angle moves with vA.


**B41 | A wave born at a defective collision.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A wave can appear while still damped. A new signature and a successful pruning criterion are distinct onsets.  
**Source scope:** The wave is born damped; steady onset is at α₀ = 12.70.


**B42 | Interlacing keeps the interior real.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Interlacing works while its positive weights work. The analogy suggests looking for ordered bracketing, not borrowing the real-spectrum conclusion.  
**Source scope:** On the divisor some gi → 0 and the interlacing pins break (B86).


**B43 | The last metric choice is removed.**  
Atlas grade: theorem. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** The coefficient is forced only once the closure convention is fixed. Preregister the experimental model before optimizing a threshold.  
**Source scope:** The choice of T itself is fixed only by the canonical closure T = G; any other T needs its own derivation.


**B44 | Five keeps the sectors apart; the small block drives the large one.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A small invariant block supplies a lower witness for the larger norm, not a global upper bound. A stubborn small branch can expose a proposed global certificate.  
**Source scope:** Five dimensions are sufficient for the chosen 2 + 2 + 1 profile, not necessary for transient growth.


**B45 | Curvature over a provably flat connection.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Ambient flatness can coexist with curved component bands. A vanishing total is not proof that each conditioned part is quiet.  
**Source scope:** The source’s amplitude A = −5√2/16 belongs to its own family; here the family is a spin-1 in a field.


**B46 | The failure to close is the mechanism.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The defect discarded by a tentative step is exactly the correction needed to return. Treat failed placements as measurements, not merely rejected samples.  
**Source scope:** Retracting back onto the manifold removes the defect at the cost of a normal correction; that correction is the feedback.


**B47 | The same operator rebuilds the choreography.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** An orbit replay is not a derivation of the proposed generator. If two readers replay the same ruler, compare what each predicts under edits.  
**Source scope:** The five-step reconstruction from Aintr is the source’s measurement; what is recomputed here is the orbit it must reproduce.


**B48 | The seam is a Schur complement.**  
Atlas grade: derived. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Elimination retains a correction at the interface. For the ruler target, test what survives across a cut; do not call the cut a Schur complement without a model.  
**Source scope:** The physical identification of an interface with this block form is the hypothesis, not a theorem.

- **Embedded X01 | Schur memory as one channel measure:** For H=[A B; B† D], retain dM(E)=B dED(E) B†. Then Σ(z)=∫dM(E)/(z−E), K(t)=∫e−iEt/ℏdM(E), and contours recover Bf(D)Q B†. Keep hidden initial-state forcing as well. Exact for the declared self-adjoint block model. **Transfer check:** At a cut, retain cross-cut marks, exact supplier rows and the pinned event. Do not claim a Schur-complement theorem for this combinatorial object.
- **Embedded X08 | Entropy misses the signed Schur offset:** For a fermionic correlation matrix, keep the declared Schur construction and signed boundary log-odds. C and I−C share entropy while the signed offset changes sign (reported example ±0.417419). Use the scalar only with its correlation and coupling record. **Transfer check:** Try matched equal-count snapshots with distinct signed supplier balances. Separate missing from overused distances before taking magnitudes.

**B49 | One locus, three names.**  
Atlas grade: conjecture. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The checked figure-eight factorization and general torsion conjecture have different grades. Require a scope label for any apparently universal coincidence.  
**Source scope:** The general identity is the cited conjecture; only the figure-eight factorization is checked here.


**B50 | Which factor stops the arc sets the class.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Different factors end an admissible arc for different reasons. Record whether the clock hits a within-side repeat, a cross-side repeat, or neither.  
**Source scope:** The two-factor form is the figure-eight’s; for other knots the branch factor is the discriminant of the Riley polynomial.



### Cards B51–B75

**B51 | The whole classification is one comparison.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Reciprocity can re-express a condition in fewer variables. The knot equivalence is separate from the reciprocal-polynomial algebra already familiar to the team.  
**Source scope:** Holds for any reciprocal polynomial; for two-bridge knots it also decides whether the arc reaches β = 0.


**B52 | The endpoint decides, not the size.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The endpoint classification survives a rescaling that changes gap sizes. Prefer an event the experiment can recognize without tuning a numerical threshold.  
**Source scope:** Gap sizes depend on the coordinate normalization; the endpoint criterion does not.


**B53 | Two curves, one source.**  
Atlas grade: conjecture. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Two limits of one family need not have the same proof status. A common source does not make two ruler readouts interchangeable.  
**Source scope:** MMR is a theorem; AJ is proved for many two-bridge knots and conjectured in general.


**B54 | Three ways for the bound to fail, and they are nested.**  
Atlas grade: measured. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Nested tests fail at different walls. Keep separate flags for a lost certificate, a repeated distance, and a stuck enumeration.  
**Source scope:** The nesting of the first two is forced; where the exceptional points sit depends on the family.

- **Embedded I05 | Retarded response is not a Hermitian tangent:** Adding iη to denominators regularizes a response weight to 1/(Δ²+η²), but the resulting Vη is not a self-adjoint projector tangent. Keep response and geometric interpretations distinct. The regulator-to-zero error is O(η²) at fixed open gap. **Transfer check:** A regularized solver or FFT can nominate rows; it cannot reject a candidate. A reject must survive exact integer or rational replay at the same constraints.

**B55 | Where the geometry fails is a wall of its own.**  
Atlas grade: theorem. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** The same determinant sign can represent opposite inertia. Before using a scalar sign as a gate, show that it distinguishes the admissible and inadmissible cases.  
**Source scope:** det g > 0 certifies nothing by itself: in the core both eigenvalues of g are negative.


**B56 | A curve and a point do not meet.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Do not equate loci just because a plot draws both as a wall. Count independent conditions in the new target.  
**Source scope:** A Hermitian metric is semidefinite, so det g = 0 is touched, not crossed, and there is no two-sided wall (B90).


**B57 | Zero length, and still moving.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A nominally zero reading can coexist with motion under an indefinite pairing. Require a positive observation before inferring that silence means no change.  
**Source scope:** On the inner and outer walls of B55 the kernel is transverse instead: those are folds, not null strata.


**B58 | A collective cone exceeds its parts.**  
Atlas grade: conjecture. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The log correction is proved; the larger cone inference is not. For rulers compute cross-block returns rather than assuming joining improves capacity.  
**Source scope:** Subadditivity is a theorem; the step from less obstruction to a larger admissible cone is the conjecture.


**B59 | Two cones, deliberately not identified.**  
Atlas grade: reading. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The domain where we want an answer is not the domain where the instrument may be used. Keep that distinction in the notes and in code.  
**Source scope:** This is a rule of the atlas, graded as a reading.


**B60 | Saturation flags a hidden rank-one structure.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Equality diagnoses aligned measured directions, not small ambient dimension. Check if cheap probes are redundant rather than complementary.  
**Source scope:** The forward statement needs the tangent space to be one complex line; at a special symmetry point equality can occur without it.

- **Embedded I01 | The curvature deficit measures departure from a complex line:** For X≠0, c=Tr(YX†)/‖X‖² and D=‖X‖²‖Y−cX‖². The nonnegative deficit D=gVVgWW−gVW²−Ω²/4 vanishes exactly on the complex line. This is more informative than the inequality alone. **Transfer check:** Track the actual equality residual, not just inequality slack. On S8 only an equality characterization for the combinatorial count is useful; the IQGT complex-line condition cannot be borrowed.

**B61 | Size and mass cannot scale the same way.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The Bohr scaling is a consequence of fixed constants in its model. Nothing here fixes a scale law for ruler gaps.  
**Source scope:** Exact within nonrelativistic quantum mechanics; relativistic and recoil corrections are parts per million.


**B62 | The station travels twice.**  
Atlas grade: conjecture. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A shared hidden variable manufactures correlation. Match diameter and cut position before deciding the clock has independent signal.  
**Source scope:** The galaxy numbers are the source’s; what is computed is the mechanism on synthetic galaxies.


**B63 | A rescaling can only be seen as a running.**  
Atlas grade: reading. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** A global rescaling is invisible without a comparison standard. Keep both physical ruler coordinates and normalized cutoff fractions; don't silently mix them.  
**Source scope:** The transfer to a units-rescaling cosmology is a reading.


**B64 | One operator, five names.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Several names share an algebraic invariant under declared normalization. Multiple labels for the same calculation do not provide independent checks.  
**Source scope:** The value reading K = tan θ uses the calibration’s normalization of continued-fraction transports; the other links are general.


**B65 | Two diagnostics, not two views.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Cluster identification and response strength are separate. A reader can reconstruct a ruler yet be poor at choosing its next placement.  
**Source scope:** Neither number bounds the other in general; the quadrant reading is interpretive.


**B66 | The wall is branched, and squareness is why.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Squaring loses orientation and branches at zero in the stated Gram model. In the ruler model, test the two directions explicitly before quotienting by reflection.  
**Source scope:** For N ≠ d + 1 the Gram invariant is not a square of anything and the cover does not exist in this form.


**B67 | A record that is a group element.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A closed observed path can have a nontrivial lifted record. This suggests comparing what returns after a cycle of cut operations, not postulating a ruler gauge group.  
**Source scope:** On isotropy strata (collinear configurations in three dimensions) the lift is obstructed and the connection is undefined.

- **Embedded I06 | A scalar curvature trace drops matrix information:** For rank k>1, Ω is the trace of the non-abelian curvature; the scalar trace does not retain its traceless sector or matrix holonomy. Retain matrix-valued projector curvature and a frame/connection when those are required. Do not interpret scalar trace loss as proof that all projector data lose the non-abelian sector. **Transfer check:** Record both mark-pair addresses and the event in which they compete. A trace or histogram can count a defect without locating its suppliers.

**B68 | Paired spectrum is where the integers come from.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Paired eigenvalues and unpaired zero modes play different roles. Reflection-paired cases and reflection-fixed cases need separate accounting.  
**Source scope:** The finite ledger needs the spectral density only through symmetric functionals.


**B69 | A gap predicts a rate, and picks the route.**  
Atlas grade: measured. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A limiting ratio predicts a rate only with a verified limiting step and separation. Don't extract asymptotic speed from the finite k ladder.  
**Source scope:** The 42-direction ranking is the source’s.


**B70 | Two null-space questions, and confusing them costs a programme.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Distinguish tangency along a class from the cost of crossing it. In the atlas the diagnostic is a split exponent, not just the size of the gap.  
**Source scope:** Higher-order tangencies give other exponents (B90); the two shown are the generic ones.


**B71 | Distance is blind to orientation; holonomy is not.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** An absolute reading loses the sign. Keep left-to-right and right-to-left return streams before averaging.  
**Source scope:** With more bands the identity becomes an inequality and det g carries some independent information.

- **Embedded X04 | Cancellation is not removed path work:** For signed rᵢ, Lrec=2Σ|rᵢ| and Dend=2|Σrᵢ| differ by 4min(R₊,R₋). A work bound needs a specified lift, metric lower bound and nonzero bath friction; it does not follow from endpoint ratios alone. **Transfer check:** Keep signed increments alongside unsigned total and final displacement. Use endpoint-preserving reordered gaps as a negative control, since reversal alone may only relabel.
- **Embedded I06 | A scalar curvature trace drops matrix information:** For rank k>1, Ω is the trace of the non-abelian curvature; the scalar trace does not retain its traceless sector or matrix holonomy. Retain matrix-valued projector curvature and a frame/connection when those are required. Do not interpret scalar trace loss as proof that all projector data lose the non-abelian sector. **Transfer check:** Record both mark-pair addresses and the event in which they compete. A trace or histogram can count a defect without locating its suppliers.

**B72 | The gap is a stiffness.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Sensitivity comes from the gaps actually connected by the perturbation. A nearest wall matters only if the allowed edit reaches it.  
**Source scope:** As a gap closes its compliance diverges; at an exceptional point the map is no longer linear (B70).

- **Embedded X02 | Absorption reads the quantum metric:** For a ground-state spectral model, g e = (1/π)∫₀ ∞ Im α e (x+i0)/x² dx. Retain dipole strengths, full positive-frequency support and conventions. Finite probe samples do not replace the integral; infrared convergence matters. **Transfer check:** Calibrate coverage against all exact differences in the declared range; a finite probe does not license missing short distances. No optical sum rule is transferred.
- **Embedded I05 | Retarded response is not a Hermitian tangent:** Adding iη to denominators regularizes a response weight to 1/(Δ²+η²), but the resulting Vη is not a self-adjoint projector tangent. Keep response and geometric interpretations distinct. The regulator-to-zero error is O(η²) at fixed open gap. **Transfer check:** A regularized solver or FFT can nominate rows; it cannot reject a candidate. A reject must survive exact integer or rational replay at the same constraints.
- **Embedded I07 | Spectral equality fixes the active couplings:** The sharp HS gap bound requires every active pair at the minimum gap, and k equal nonzero singular values of the coupling block at the drive norm. A zero drive is the trivial equality case and must be handled separately. Speed-bound equality additionally needs the relevant gap and drive extrema along the whole path. **Transfer check:** Characterize nontrivial equality before chasing a strict margin. Separate saturated singletons or zero change from saturation with real block load.

**B73 | An exponent derived, not fitted.**  
Atlas grade: theorem. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** Count the powers from the normalization, gap and cancellation individually. This is a discipline for proving exponents, not a source of a Sidon exponent.  
**Source scope:** A higher-order exceptional point changes the counting.


**B74 | A degenerate stratum repels.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A conserved quantity can rule out approach under a declared metric. Don't assume a ruler has that conserved quantity.  
**Source scope:** If the kernel of g is transverse rather than tangent, the stratum is a fold and the argument changes (B57, B179).

- **Embedded I03 | A degenerate interface can be polar or a fold:** Clairaut reflection applies when the tangential metric collapses and the Killing symmetry supplies the conserved quantity. A transverse kernel instead makes a fold; the same reflection conclusion does not follow, and continuation needs extra structure. General leading-order parity is B114. **Transfer check:** Separate a real empty extension set from a singular or lossy coordinate change. Replay any proposed wall in raw mark coordinates.
- **Embedded I04 | A narrow open gap can guide the path:** In H=cos(3x)σx+sin(3x)σy+2.5yσz, gxx=9/[4(1+6.25y²)] pea
ks at y=0. The open-gap line is crossed; turning occurs where gxx reaches the conserved level. Do not call an exact gap closure traversable from this model. **Transfer check:** A near-tie is not a barred move. Retain the whole set of tied legal candidate rows; use fixed tie breaks and an exact checker.

**B75 | The middle of an ordered spectrum cancels.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Interior cancellation and edge reinforcement come from opposite denominator signs. Compare the two ruler ends separately before adding their signals.  
**Source scope:** The cancellation is leading-order; the size of what remains depends on the weights.



### Cards B76–B100

**B76 | A degenerate point is a count in hiding.**  
Atlas grade: conjecture. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** One singular feature can unfold into many resolved features. Do not equate the number of coincident distances with the number of independent ways to fix them.  
**Source scope:** The 24 > 16 counterexample is the cited external result; what is computed here is the unfolding mechanism.


**B77 | The dictionary’s extremal limit is a packing number.**  
Atlas grade: conjecture. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** An angular threshold leads to a packing problem only after the precise spherical encoding is specified. Not a shortcut to an extremal ruler result.  
**Source scope:** Kissing numbers are known exactly only in a few dimensions; the dimension-11 record is cited.


**B78 | One contour, any function, no eigenvectors.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** One contour can read a block without choosing eigenvectors. In the new setting, seek summaries that stay honest when labels cannot be resolved, and record the information lost.  
**Source scope:** The contour must stay separated from the rest of the spectrum; as it is squeezed the integral’s conditioning worsens.

- **Embedded X01 | Schur memory as one channel measure:** For H=[A B; B† D], retain dM(E)=B dED(E) B†. Then Σ(z)=∫dM(E)/(z−E), K(t)=∫e−iEt/ℏdM(E), and contours recover Bf(D)Q B†. Keep hidden initial-state forcing as well. Exact for the declared self-adjoint block model. **Transfer check:** At a cut, retain cross-cut marks, exact supplier rows and the pinned event. Do not claim a Schur-complement theorem for this combinatorial object.
- **Embedded X06 | A trace drops Jordan data that an operator retains:** For J=λI+N, N²=0, f(J)=f(λ)I+f′(λ)N. Its trace erases the nilpotent part. Preserve the cluster projector, nilpotent block and branch of f when the operator response is needed. **Transfer check:** Compare a full addressed record against its trace-like census on the same pair of candidates. Require a separating exact next response; no Jordan theorem is imported.

**B79 | When the vector is unavailable, take the phase.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The phase count returns multiplicity, not identity. Knowing how many violations happened does not say which previous pair produced the echo.  
**Source scope:** The integer says how many zeros the loop encloses (with multiplicity); it does not say which eigenvalue is which.


**B80 | The running is measured from two sides.**  
Atlas grade: measured. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The conversion from a running entropy to a census uses uniform density. A nonuniform ruler archive is not an admissible stand-in for that assumption.  
**Source scope:** The bridge assumes a uniform level density; it is asymptotic in the size of the region.


**B81 | The transport is flat; the bundle keeps the curvature.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A topologically flat whole does not erase the components' responses. Quotients and sums can hide the part that decides an extension.  
**Source scope:** At a collision the individual band curvatures diverge (B73) while the block stays bounded (B35).


**B82 | The recessive constant crosses the collision.**  
Atlas grade: derived. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A finite formula for a connection does not settle the unknown recessive coefficient. Preserve the open part rather than filling it with analogy.  
**Source scope:** The three Catalan rates are source measurements on that field; which closed form ρc(λc) takes, and the Stokes cusp, stay open.


**B83 | The frame is part of the instrument.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The same sample can look different in different frames. Freeze rulers and test the new clock, rather than changing the pool along with the instrument.  
**Source scope:** The source’s 2.7% → 25.8% and 1.7 × 10⁻⁵ are its own run.


**B84 | Two sectors say what, one says why.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The perturbing sector is named separately from the base sectors. Split out the extra data the proposed reader needs.  
**Source scope:** The decomposition is exact; the clean separation of roles is asymptotic.


**B85 | The real part of a rank-one complex form is never definite.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The transpose and the adjoint produce different signs. Treat any signed or directed kernel on rulers as unlicensed until its positivity is shown.  
**Source scope:** For the sesquilinear form uu† the real part is semidefinite and the statement is different.


**B86 | The pairing that pins the geometry shut degenerates on the divisor.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The symmetrizing pairing itself can fail at a divisor. Track the condition number or feasibility margin of the certificate, not just its numerical output.  
**Source scope:** On the divisor B ceases to exist, which is where defective collisions can sit (B42).


**B87 | A symmetry that forbids the linear coupling makes the degeneracy quadratic; where it allows it, or is broken, the crossing is conical.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Allowed coupling is decided by the actual action; symmetry names are not enough. Compute how reversal acts on any proposed odd ruler statistic.  
**Source scope:** The weights must be read from the actual action; naming the group is not enough (Z₃ allows what SO(2) forbids).


**B88 | Shape space is a crystal: uniaxial when protected, biaxial when not.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Perturbing mass changes the arrangement of degeneracies. Use asymmetric ruler controls rather than thinking the symmetric benchmark exhausts the geometry.  
**Source scope:** Positions depend on how distances are weighted by mass; the uniaxial–biaxial split does not.


**B89 | Reciprocity breaks at first order; conductance can only see it at second.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A signed directional response appears one order before the even response in this model. Invent an odd timing channel before squaring or symmetrizing it.  
**Source scope:** Two-terminal conductance only; multi-terminal resistances can be odd in the field.


**B90 | The clock exponent says whether a system is open.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Generic square-root and linear laws arise from different degeneracy structures. A clock exponent cannot be imported from the analogy.  
**Source scope:** Tuned tangencies give larger exponents; the horizon reading is an analogy, graded H inside a T card.


**B91 | The licence lapses before the metric degenerates.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The loss of a positive Gram license precedes metric degeneracy in the declared plane. A readable score can outlive its power to certify anything.  
**Source scope:** A two-band family has zero slack and no interval between the walls (B23). The scope is a two-parameter plane; inside a larger perturbation space the restriction to a plane is not the full object.


**B92 | The determinant discards exactly one wrap.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Endpoint compression forgets integer phase wraps. Late cancellation in a final count need not erase the events that occurred between endpoints.  
**Source scope:** The integer depends on the branch convention; its changes, not its value, carry the information.


**B93 | A branch condition is not a positivity condition.**  
Atlas grade: conjecture. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A branch-based count is not positivity. Do not conclude a candidate supports a nonnegative law because a signed summary exists.  
**Source scope:** For the full zeta-regularised eta of an unbounded operator the finite count is the leading piece; the regularisation is cited, not rebuilt here.


**B94 | A ledger that is Lipschitz in the forgiving metric cannot mark a wall.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A uniformly Lipschitz intensive score goes quiet under small normalized defects. Good warning against basing an exact rejection on a washed-out bulk average.  
**Source scope:** A Lipschitz observable cannot be bounded below while the defect is not — it can never mark a wall.


**B95 | The threshold profile reads the cycle type.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Cycle type and placement are independently visible to different readings. Make controls holding one fixed while changing the other.  
**Source scope:** The profile is blind to placement; the per-cell demand reads placement and is blind to cycle type.


**B96 | The gap between the rails is the supply.**  
Atlas grade: reading. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A mismatch of return routes is the organizing picture, not a mechanism. Translate into an explicit left/right witness before counting anything.  
**Source scope:** This is a reading: it orders the picture, it does not supply the mechanism.


**B97 | A threshold ratio is a Smith coordinate.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The Smith chart is a convenient coordinate for a ratio. A useful display of a ruler is not automatically an optical or extremal law.  
**Source scope:** A point on the chart is not a measured electromagnetic reflection coefficient.


**B98 | The atom and the film share an addition law.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** An addition law may agree across two coordinate charts while the underlying dynamics differ. For a repeated reducer, check its composition on actual data.  
**Source scope:** A complex film map needs a conjugate in the denominator before it is a disk isometry.


**B99 | A shell wall separates into two contributions.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The two signed terms must be independently known to carry predictive weight. Do not fit one from the total and call the split an explanation.  
**Source scope:** With inferred Zeff this is a parametrization, not an independent prediction.


**B100 | The echo crosses a circle, not a radius cutoff.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The boundary is relative to a baseline record, rather than to zero. For a placement test, report which previous return the new arrival changes.  
**Source scope:** A finite detection threshold moves the boundary; the identity is not a measured reflectance law.



### Cards B101–B125

**B101 | The thin end is a shunt with a reference plane.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A reference plane changes the reported phase. Declare the origin and clock convention before comparing two scans.  
**Source scope:** DC conductance or threshold energies do not supply the optical response this needs.


**B102 | Ratios need an anchor to recover binding.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Ratios reconstruct only after an anchor is supplied. Endpoint normalization matters when a record otherwise knows only relative changes.  
**Source scope:** Threshold reconstruction does not rebuild a wavefunction or optical matrix elements.


**B103 | Three cumulants recover three transmissions.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Recovery from moments depends on channel count and root separation. A few distinct cumulants are not a proof of a unique ruler.  
**Source scope:** Near-repeated roots make the inversion ill-conditioned; more channels need more cumulants.


**B104 | Silence is certified by finitely many moments.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Finite silence is exact for a finite, time-invariant transfer of known dimension. On rulers, prove a stopping length from the actual readout rather than using a fitted effective dimension.  
**Source scope:** Silence is relative to these input and output maps; it does not say the hidden state is absent.


**B105 | Discarded products return as an associator.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A reduction can discard terms that reenter later. Compare merge-then-read with read-then-merge, and name the missing cross returns.  
**Source scope:** A reduced calculus is associative only where the displayed defect vanishes on the intended domain.


**B106 | One more color resolves this blind census.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** One separating modular read is a proof of inequality; matching samples is not equality. Look for small exact separating witnesses, not another prettified score.  
**Source scope:** An equal residue would not certify equality; this is a finite census, not completeness of the colored Jones hierarchy.


**B107 | A knot does not fix its field loading.**  
Atlas grade: derived. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Initial data and relaxed data have distinct licenses. Matching the starting ruler fingerprint need not predict whether a prefix can extend.  
**Source scope:** Independence of the initial map does not survive relaxation; minimization can change topology.


**B108 | The same local record can lead to opposite futures.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The joint phase is missing from both local records. Keep the link between the original arrival and its later return, not just the two marginal counts.  
**Source scope:** Dephasing changes the global state; it is not a cost-free intervention.


**B109 | The moving subspace has a Fisher speed.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Motion and entropy are different quantities here. Don't assign a cost to a changing ruler projection without a definition and proof.  
**Source scope:** The state stays uniform on its support, so its entropy stays ln k; a bath is needed to assign a cost.


**B110 | A silent direction can change the next response.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A currently silent change can alter the next derivative. Measure extension options at a stopped clock, not just whether the prefix happens to be Sidon.  
**Source scope:** Freezing the eigenbasis can erase the three-state terms that carry the effect.


**B111 | The bath reads a response at its own rate.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Sensitivity depends on the declared time-weighting. Compare timing probes at equal mark budget, not at an arbitrary fitted response frequency.  
**Source scope:** Other baths need their own weights; no finite-rate exact work equality is asserted.


**B112 | The kernel decides whether the SLD exists.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** At a kernel, compatibility is an exact extra requirement. Regularization can be diagnostic but not a certificate of zero-supplier closure.  
**Source scope:** A γ-regularized solve is not an exact solution at finite γ.


**B113 | The outer gap holds what the inner gap cannot.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The outer gap can stabilize a block despite instability inside it. A group-level survivor may be certified even when individual candidate identities are unresolved.  
**Source scope:** The constant-one operator-norm version needs spectral-order or interval hypotheses.


**B114 | The first surviving derivative is still tangent.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A reparametrization can expose a first nonzero tangent without being invertible at zero. Verify a clock change before calling it new information.  
**Source scope:** Odd m separates the two sides; t = εm is not a local diffeomorphism at zero.


**B115 | Three distances lose the triangle’s orientation.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Mirror configurations share the distance record but lose signed orientation. Split reflection from genuine noncongruent equal-tag witnesses.  
**Source scope:** The distance-record metric is not the round mass metric that drives the motion.


**B116 | A permutation count is a projector distance.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A distance conversion preserves exactly the defects it starts with. It does not create a new barrier just because it is written in projector language.  
**Source scope:** The two vanish together, so the bridge gives no obstruction to soficity.


**B117 | Swaps are the extremal shuffle.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The generator type explains how two metrics compare. Shuffling to a null control must preserve what it claims to preserve.  
**Source scope:** Lower equality only when U = V; a rigidity statement about finite distance, not non-soficity.


**B118 | Every spin gives a larger saturated band.**  
Atlas grade: derived. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** Saturation persists in a structured larger family, not for generic larger dimensions. Look for the family-level reason rather than extrapolating one exhibit.  
**Source scope:** Generic multilevel perturbations need not saturate; match orientation before signing the Chern integer.


**B119 | The metric dipole also bends the path.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Differentiating a metric gives a candidate connection only while the metric works. Raw ruler gaps do not arrive with such a connection.  
**Source scope:** At a fold the inverse metric fails and continuation needs extra structure; not every Hall tensor is a geodesic force.


**B120 | The data decide which grain can be named.**  
Atlas grade: measured. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Report the grain that survives independent splits. If only a class-level separation survives, don't name particular marks as the cause.  
**Source scope:** PCA stability does not measure Berry curvature or establish a physical transition.


**B121 | At the coplanar wall the transport splits into a shape pair and three shears.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A controlled wall splits the problem into independent blocks, then a deeper stratum changes that split. Use explicit dependency checks on the ruler components.  
**Source scope:** At the collinear stratum w₂ = w₃ = 0, where a second eigenvalue of G vanishes.


**B122 | A Jordan block grows before it decays exactly when κ = |μ|/b > 2.**  
Atlas grade: theorem. **Disposition:** Uniform scaling / S9 proof hygiene.  
**Erdős reading:** A transient threshold is relative to a declared norm. This is a warning against relaunching the parked nonnormality statistic in a new frame.  
**Source scope:** In a metric where the operator is normal there is no transient at all; the bound belongs to the norm.


**B123 | Leave the orthogonal projectors and the overlap can exceed the rank.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The rank cap rests on orthogonal projectors; a bare idempotent is not enough. Keep pointwise integrality and nonnegative mixture constraints separate.  
**Source scope:** On orthogonal projectors (P = P†) q is positive and the cap holds; a restricted family carries its own inertia.


**B124 | A metric wall can sit where no eigenvalues meet.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A representation wall need not be a collision wall. Distinguish a measurement breakdown from a genuine repeated distance.  
**Source scope:** This is an oblique family; for orthogonal projectors the form cannot change sign.


**B125 | The trace-log of the imported form-space operator starts with the Einstein term.**  
Atlas grade: conjecture. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The leading trace-log term is specific to its imported curvature operator. No curvature model for a ruler follows.  
**Source scope:** The covariant variation, the branch and the form-space normalisation are further inputs; the projector metric of B1 is a different object.



### Cards B126–B150

**B126 | The selected trace-log answers every source probe; finitely many fix it.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** An unperturbed scalar is weaker than its family of responses. Ask a fixed ruler ledger several declared questions rather than trusting one number.  
**Source scope:** The unperturbed number ZC alone does not determine the subspace; without positivity the response is not a measure.


**B127 | Regularised response caps at 1/η and saturates only on a kernel.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A maximal regularized response detects an exact kernel, but conditioning worsens as the regulator vanishes. Prefer exact discrete witnesses to tiny numerical margins.  
**Source scope:** As η → 0 the bound becomes poorly conditioned; the specified field-Jacobian identification is excluded.


**B128 | The defect and the branch guard share one budget: δ + g² ≤ 4.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A defect and a branch margin can share a budget only in the proved geometry. Don't subtract two arbitrary ruler scores and call it a bound.  
**Source scope:** At g = 0 (R has −1 in its spectrum, as at δ = 4) the principal branch selects nothing.


**B129 | Which-path knowledge and visibility are two entries of one Gram.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Visibility loss can be caused by mixedness, not failure of positivity. A weak classifier need not diagnose the obstruction.  
**Source scope:** A loss of visibility alone is not a negative direction of any Gram; it can be mixedness.


**B130 | Below the gap, the optical response and the quantum metric share a null space.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Positive weights below a pole prevent cancellation; signed weights between poles can hide a nonzero signal. Keep raw side-specific counts when using a combined probe.  
**Source scope:** Between poles: H₀ = diag(0, 1, 2) with couplings 1 and 2 has α = 0 at y = x² = 4/3 while g = 2.


**B131 | Two optical readings bound the metric from both sides.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Two-sided bounds need an independent budget to close. If a ruler test has only one side, don't fill the other from its calibration.  
**Source scope:** Without the budget F only the lower bound survives; an empty interval means the hypotheses fail.


**B132 | A probe set either certifies the target or leaves an invisible perturbation.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A new measurement either lies in the old linear span or supplies a witness that the old measurements miss. Adapt this as a certificate challenge, with a separate check on nonnegative laws.  
**Source scope:** Special observed values (exact zeros on a positive boundary) can carry extra information this uniform statement ignores.


**B133 | The off-diagonal block counts the mixed channels.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The off-diagonal block exactly measures a lost cross term only on the declared orthogonal model. On ordered events build the cross term directly.  
**Source scope:** For an oblique (Riesz) projector or a generic thermal correlation matrix the identity needs modification.


**B134 | A gapped Gram limit selects a line; the minimal solution is that line.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The gap selects a line; without it the selection is ambiguous. Keep near ties in candidate scores rather than force a winning placement.  
**Source scope:** Without a gap the top line need not be unique; a line is selected, not an arbitrary subspace.


**B135 | Dual transport conserves the pairing, not the Euclidean metric.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The conserved dual pairing is not the Euclidean length. If a coordinate change supposedly changes the answer, test what was kept fixed.  
**Source scope:** A coordinate change with an untransformed Euclidean metric changes the instrument; conservation alone does not identify a number.


**B136 | The eigenline curvature is certified from the spectrum, and the bands sum to zero.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The sum over bands forgets the partner information that individual terms use. Keep the ordered carrier of a ruler collision.  
**Source scope:** At a degeneracy the denominators vanish; an arbitrary parameter-dependent change of basis is not a gauge transformation here.


**B137 | Non-normality is connection energy.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Connection energy is an identity with unitary edges. A cheap scalar gap statistic would not be the same object without an exact transport model.  
**Source scope:** Non-unitary edge blocks break the identity; the scalar case reduces to the weighted Dirichlet identity.


**B138 | Join edges force thickness three: C₇[K₄] is not biplanar.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A plain edge budget can prove what a more elaborate diagnostic cannot. Seek direct combinatorial bottlenecks, but do not import the planarity count.  
**Source scope:** At r = 3 the join edges (63 for n = 7) fit under the budget (76): the count proves nothing there.


**B139 | A traceless perturbation enters the zeta ledger at second order.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The zero linear term comes from tracelessness, not from ignoring it. A cancellation claim needs its exact constraint and convergence domain.  
**Source scope:** Without tracelessness a first-order term returns; outside the convergence radius the series fails.


**B140 | The projector is Lipschitz while the gap holds; its eigenvectors need not be.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The whole projector can stay stable while its eigenvectors turn. Report robust groups and unstable representatives separately.  
**Source scope:** When the margin closes (a cluster member meets the contour) the bound becomes vacuous.


**B141 | A gapped census obeys an area law and ignores the region size.**  
Atlas grade: measured. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A boundary law follows from decay, not merely from naming a boundary. Near-end ruler evidence does not say the interior can be discarded.  
**Source scope:** At a gapless point (an extended Fermi surface or a Dirac node) the area law fails.


**B142 | The cubic form of the volume metric is its Christoffel data; geodesics close in form.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The cubic data come from a differentiable Hessian metric with commuting derivatives. The analogue is to look for a third response, not to assert a ruler geodesic.  
**Source scope:** Off the open cone, at det G = 0, the potential and the metric diverge.


**B143 | Boundary rates split on the smooth divisor and merge at its corner.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Two rates separate on a smooth approach and merge near a corner. Test a clock map on simultaneous collisions as well as isolated repeats.  
**Source scope:** The singularity class of the corner in Arnold’s hierarchy is not settled; the Lyapunov operator A₀ has a single rate everywhere.


**B144 | Gluing keeps the resolvent bound when the coupling is small.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Weak seam coupling gives a norm bound with an explicit margin. Across an ordered cut, measure cross-pairs before treating blocks as independent.  
**Source scope:** Beyond the smallness condition there is no guarantee; a non-normal block amplifies a large seam.


**B145 | The pseudospectrum of a coupled block bulges like √(ε|μ|), not ε.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The singular-value product and difference explain the bulge; the square root isn't a fitted trend. No comparable ruler exponent has been shown.  
**Source scope:** For a normal operator the radius is ε; the square-root law is the signature of the coupling.


**B146 | The permutation coboundary constant of the complete complex is k/3.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Triangle defects counted over stars reveal whether labels close consistently. Use exact additive cycles as a separate reader, not the permutation k/3 constant.  
**Source scope:** For F₂ coefficients the constant is larger at k = 4 (2) and 8 (20/7); whether F₂ reaches k/3 at larger powers of two is open.


**B147 | A cycle’s entropy deficit scales to 2ζ(3).**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Parity controls the asymptotic constant and normalization can erase it. Preserve even/odd and reflection strata when comparing ruler clocks.  
**Source scope:** Normalising by λmax loses the reading: a 3-cycle would then score zero.


**B148 | Under a tensor product the misses multiply.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Misses multiply in a special tensor model. Independent candidate families cannot be assumed to multiply their exclusions.  
**Source scope:** This is not a finite-depth composition law for arbitrary full-rank commutator stress.


**B149 | Apéry’s polynomial sits inside the Catalan transport.**  
Atlas grade: measured. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Shared characteristic polynomials are a clue, not a connection already demonstrated. The right follow-up is to exhibit matched dynamics or a counterexample.  
**Source scope:** This is an observation about spectra; whether it reflects a relation between the constructions is not settled.


**B150 | The constant is recovered, not chosen.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A compatibility law induces a constant without determining it. Don't turn a free scale in a ruler model into a predicted constant.  
**Source scope:** The value of the constant is not predicted: a trace-free law with matter conservation admits every Λ. This is the unimodular-gravity reading (classical), quoted here with its hypotheses.



### Cards B151–B175

**B151 | The offset is the log-odds of empty against full.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A signed empty/full contrast preserves information entropy can lose. Keep absence and excess as separate books before combining them.  
**Source scope:** Exact 0 or 1 occupations make the trace undefined; a regulator must then be stated.


**B152 | A particle–hole symmetry pins the offset at zero.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Cancellation at reflection symmetry says nothing about asymmetric cases. Include both in a matched control, with protected fixed points labelled.  
**Source scope:** The protection is a property of the region and the symmetry together; an odd interval has an unpaired sublattice and carries a nonzero offset.


**B153 | The offset is a rapidity: τ = 2 artanh a.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The algebraic rapidity is exact, but the endpoint limit and alternating sign are separate claims. Ratios must keep the sign ledger.  
**Source scope:** The endpoint is a large-size limit, not a finite-L identity; the sign alternates with (−1)n and is a separate statement from the magnitude.


**B154 | One temperature exactly when the entanglement Hamiltonian is the physical one plus a constant.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A probe that sees only traceless changes cannot see a scalar offset. Missing degrees of freedom should be named rather than treated as zero.  
**Source scope:** The test fixes KA up to λI; the offset (B151) needs the empty/full ratio, a separate calibration.


**B155 | On the shape sphere the Gram spectrum is cos²ϑ and 1.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Invertibility and a separating gap are different. Absence of a collision does not make the nearest-wall direction unique.  
**Source scope:** At the poles the gap closes: invertibility (det M → 1) does not supply a projector.


**B156 | No global most-rigid direction on the shape sphere: the poles sum to χ(S²).**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Local preferred directions need not fit into one global field. A moving cut may need a rule that changes at actual branch points.  
**Source scope:** With unequal masses the poles are no longer protected and the degeneracy becomes a genuine cone, with half-integer index and eigenvector holonomy −1.


**B157 | Knot complements carry an integer record; a mirror-symmetric knot records zero.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The signature records topology under its own hypotheses. A vanishing odd reader on mirror-fixed inputs is a good control, not a theorem about rulers.  
**Source scope:** Seifert-fibred pieces carry fractional values (excluded at conjecture grade); torus bundles are excluded by the rigidity axiom, not proved absent.


**B158 | A large weak value is paid for in success probability.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A large response can cost success probability. Treat a spectacular separation on a single rare fiber as rare until coverage is measured.  
**Source scope:** The bound concerns the weak value itself; whether a finite-strength pointer reads it is a separate question.


**B159 | A path ledger is a potential exactly when every loop is silent.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** A consistent edge ledger can be recovered from a tree and tested on cycles. If only local distance assignments are known, cycle discrepancies locate incompatible joins.  
**Source scope:** Silence on loops gives a label, not an orientation; antisymmetry of reachability needs separate hypotheses.


**B160 | Common time is a covariant generator equivalence; projector geometry cannot set the seconds.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Without a declared frame one can manufacture common time. Fix what the ruler clock reads before comparing arrival histories.  
**Source scope:** The criterion is relative to the chosen frame; without a frame any two generators can be related.


**B161 | A hidden preservation shows as a finite return.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A hidden difference is observable only if it comes back through the declared readout. This invites a future-extension test on prefixes sharing a present fingerprint.  
**Source scope:** A nonzero kernel is not enough; only a nonzero 𝓡𝓛jΔ counts.


**B162 | Entropy produced = correlation built + heat exported.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The accounting is integrated and includes correlations. An apparent gain from merging two ledgers may come from lost correlation rather than a true saving.  
**Source scope:** It is an integrated statement; it does not assert a nonnegative instantaneous rate in a finite recurrent model.


**B163 | A torus knot’s Dirac-time arcs are its eta window.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The arc-to-eta bridge is built from separate results and torus-knot assumptions. Keep the declared hypotheses with every handoff.  
**Source scope:** The link to ρ uses three cited results (Burde–de Rham–Klassen, Lin–Herald, Atiyah–Patodi–Singer) on their own hypotheses; non-torus knots need their own computation.


**B164 | A static magnetic zero mode cannot source its own field.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** An exact zero mode doesn't source the proposed current under the static magnetic premises. Treat this as a model of a clean negative result, not a ruler analogy to push.  
**Source scope:** Stationary Maxwell–Dirac solutions with E ≠ 0 exist (Esteban–Georgiev–Séré); whether any carries linked field lines is open.


**B165 | Tilting the field into the shear trades amplification for stored stress.**  
Atlas grade: measured. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** No growing eigenmode is not the same as no transient response. On the ruler target distinguish an invalid endpoint from candidate trajectories that grow then disappear.  
**Source scope:** Fixed k, two-dimensional slice: optimizing over wavenumber and 3D mechanisms gives larger transient growth. The stress reading of the commutator is an interpretation [H]; its size depends on the norm.


**B166 | One ratio, λ/d = 13.96, predicts the vortex growth rates.**  
Atlas grade: measured. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The fastest mode fixes the scale only for the chosen shear profile. In a ruler experiment specify the source of any feature scale.  
**Source scope:** The ratio depends on which kmax is used: 0.450 (paper), 0.4446 (Michalke) or this lane’s own value, a spread of a few percent. This checks the classical premise, not the inclination results.


**B167 | The dynamo wave is born at an exceptional point.**  
Atlas grade: measured. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Birth and onset differ. Count separately the first additional signal, the first actual exclusion, and the first certificate that survives controls.  
**Source scope:** The wave is born damped; this variant onsets steadily at α₀ = 12.70, so all cyclic behaviour here is subcritical and transient.


**B168 | A constant fit to an evolving target overshoots its campaign mean.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A static fit to an evolving target is distorted by acquisition order. Compare ordered histories on a common sampling schedule.  
**Source scope:** The size of the bias depends on the evolution law and the acquisition order. It does not by itself explain the elevenfold ZrD₂ disagreement.


**B169 | No counting precision separates the evolving-state parameters.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** More precision doesn't fix shape collinearity. Pair complementary queries instead of grinding another larger instance of the same probe.  
**Source scope:** The fix is a different measurement, a two-energy interleaved ratio against controlled fluence, not a better fit.


**B170 | Russell’s universe is the inverse-cube world.**  
Atlas grade: reading. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The scaling implication is exact; the historical and physical interpretation is separate. No inverse-cube law is licensed in this target.  
**Source scope:** The mathematics is exact; the claim that this is what Russell saw is a reading (H). His masses, charge sign and periodic table fail.


**B171 | The transport is normal in its own metric; its non-normality belongs to the frame.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Changing metric can remove apparent nonnormality. A result invariant only in one frame needs its metric named.  
**Source scope:** At the wall, where gW stops being a metric on the Gram tangent space.


**B172 | The cover keeps a sign the Gram observer cannot see.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A lift keeps a sign erased by a Gram observer. Preserve the log of orientation before any convention folds two readings together.  
**Source scope:** A loop that does not encircle the wall point returns +1 in every chart.


**B173 | Majorana stars fix the Jordan form of the Weyl operator; Kerr is type D.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A quartic encodes a Weyl class under a specified bijection. Similar Jordan structure does not identify a gravitational and a combinatorial operator.  
**Source scope:** Beside a transport operator the comparison is of Jordan structure and unfolding exponents only; a Weyl tensor is not a transport operator.


**B174 | A mirror-fixed object keeps only its even readings.**  
Atlas grade: measured. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Odd probes vanish on fixed points by symmetry. Use a symmetrized ruler as a null check and an asymmetric equal-tag pair as a signal check.  
**Source scope:** Readings odd under the mirror — signature, imaginary part, the handed part — vanish on a fixed object and say nothing there.


**B175 | A boundary that returns nothing is a matched load; the horizon is one.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** No reflected signal is not the same thing as full absorption or no causal return. On rulers distinguish absence at the current clock from absence forever.  
**Source scope:** No reflection is not full absorption, and an impedance says nothing about causality; the horizon reading is structural.



### Cards B176–B200

**B176 | The outside half of a Hawking pair is thermal and blind to the pair; its offset is ω/TH.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A marginal thermal record loses joint information; the ratio is not an absolute scale. Keep return partner labels where the new question needs them.  
**Source scope:** The offset fixes only the ratio ω/TH, never an absolute scale; a bosonic mode has no “full” state.


**B177 | The ISCO is a spectral wall: a Jordan block where gravity reaches the inverse cube.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The orbital stability wall is not the horizon. Avoid merging distinct failure points just because they look alike in a rendered shape.  
**Source scope:** This is the orbit family’s generator, not the horizon; the horizon is a geometric fold (B179).


**B178 | Climb or swap: how loops permute a family of exceptional points labels the family.**  
Atlas grade: measured. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Track labels through loops; losing a mode makes the permutation readout incomplete. On ruler paths keep original witnesses through an edit cycle.  
**Source scope:** A mode leaving the tracked window breaks the labelling; only labelled modes are counted.


**B179 | A horizon’s static base and the coplanar wall share one fold normal form; only κ differs.**  
Atlas grade: reading. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A smooth fold normal form excludes the extremal case. If a display looks folded, separate true degeneracy from the chosen coordinate.  
**Source scope:** At an extremal horizon proper distance diverges logarithmically and the lapse is exponential in it: there is no fold.


**B180 | Fisher information is eight times the shape kinetic energy.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Fisher and kinetic quantities agree in the declared model, but both lose the mirror sign. Use an independent orientation channel, not another metric read.  
**Source scope:** Fidelity, like every function of G, cannot tell a configuration from its mirror image; only the oriented cover can.


**B181 | Gravity holds a flat configuration flat: ω² = 2 ∂V/∂w₃.**  
Atlas grade: measured. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The lifted coordinate gives the factor two; the sign still comes from measured examples. Do not substitute a pretty local form for a universal sign proof.  
**Source scope:** The sign for gravity is measured on samples, not proved; at a collision the slope diverges.


**B182 | Delay is not trapping: a slow return and no return differ only in the limit.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** A delayed return is not a trapped return. A cutoff clock is an observation, not a theorem that no collision or completion can happen later.  
**Source scope:** This is a conditional energy model, not a simulation of a star or a black hole.


**B183 | Non-normality has an opposite: the energy of the anti-parallel field.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Parallel and opposed energies are paired by a sign in a unitary graph model. Here the useful cue is to keep both ends of a defect, not reuse the graph identity.  
**Source scope:** With non-unitary edges the factor Aij no longer leaves the norm; the edge sum then carries weights and orientation.


**B184 | The two books are the halves of one product: a fixed budget and a signed trace form.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The two books split a fixed input budget; the budget itself changes with the field. Compare the same candidate pool before speaking of preserved mass.  
**Source scope:** The budget is an identity of a fixed field, not a conservation law: when the field itself changes, the bu
dget changes with it.


**B185 | Both books are Born sums over the transport.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The overlap weights mean probabilities only with their normalization. An empirical gap table must justify the law it is claimed to represent.  
**Source scope:** For a non-unitary edge map the weights are not stochastic and the reading has no probabilistic meaning.


**B186 | The sector flip is a quarter turn, and it swaps the two halves.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** One sector flip cannot be assumed to work for a whole family. An orientation trick that works on one ruler may fail as the cut moves.  
**Source scope:** No single sign need exist for a family: σz, σx and J have no common anticommuting sign.


**B187 | Odd loops frustrate the opposite; the double cover holds both books as one.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** An odd loop can obstruct consistency of a sign choice; the cover keeps the two readings. Candidate cycles are worth inspecting only after specifying their signs and edges.  
**Source scope:** A holonomy that carries its own sign rescues an odd loop: a half-turn σz leaves a two-dimensional set of anti-parallel fields.


**B188 | Balancing both books on an odd loop needs a third dimension; then the pentagon reaches √5.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A new dimension genuinely changes which local constraints can coexist. An extra feature should be judged by surviving configurations, not feature count.  
**Source scope:** A prescribed nontrivial transport changes the odd-cycle obstruction; the structural link to contextuality is a comparison, not one theorem with Gleason’s.


**B189 | One scalar edge is one reflecting step.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Squared book ratios erase which end is larger. The right analogy is an intentionally signed return clock, not a claim that a ruler is a reflector.  
**Source scope:** Exchanging the ends negates Γ and leaves both books unchanged: the books do not say which end is larger.


**B190 | Every edge obeys a complementarity relation, P² + V² + L² = 1.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Normalization trades away absolute scale. A dimensionless score and the raw exclusion counts answer different questions.  
**Source scope:** P and V are invariant under a common scaling of both ends; the relation does not fix absolute size.


**B191 | A constant is invisible to the connection energy; the opposite records it.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Centering is invisible to one book but counted by the other. Freeze origin and baseline for a signed clock comparison.  
**Source scope:** Centering moves the balance point: centered rank-k projectors in ℂr balance at ρ = k/r, uncentered ones at ρ = 0. The background must be declared before balances are compared.


**B192 | The opposite has a gap exactly when every component holds an odd cycle.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Odd-cycle obstruction gives a gap under positive edge weights. A bipartite supplier structure may require a different reader; no signless-Laplacian bound has been established.  
**Source scope:** On a bipartite component the opposite has a zero mode, the alternating field, and gives no bound.


**B193 | On an odd ring the two books take turns, and together they cut the worst frustration to a quarter.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Pairing two energies changes the worst case under the planar assumptions. Compare complementary scans on a worst-case witness rather than averaging pretty examples.  
**Source scope:** The frustration comes from the real plane: a complex rank-one field escapes a single loop entirely (B194).


**B194 | One loop never frustrates a complex subspace field; two incompatible loops do.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** One closure can always find a complex eigenline; incompatible closures can obstruct it. Look for two individually passable joins that cannot be satisfied by the same configuration.  
**Source scope:** This is distinct from the first obstruction, a holonomy that is not diagonalisable with unimodular spectrum.


**B195 | The two ends of one zeta pencil are the two books.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Two readers can be evaluations of one graph pencil. That is a design cue, not a number-theoretic use of graph primes.  
**Source scope:** These are graph primes, closed non-backtracking walks, not prime integers.


**B196 | A zeta zero leaves the circle exactly when its prime-trace recurrence has a minimal solution.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Minimal solutions recast an existing condition; they do not solve it. Reformulating the Sidon target in a new language is not itself progress.  
**Source scope:** This restates the graph Riemann hypothesis; it proves no case of any Riemann hypothesis.


**B197 | The triangle’s first prime keeps the cubic record that both books erase.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Quadratic books lose a cubic loop coefficient. On rulers first try a third ordered arrival record with lower-order signatures held fixed.  
**Source scope:** No prime here generates masses; the triangle supplies a coefficient, not a selection rule.


**B198 | At a good prime the Frobenius edge keeps ap² and erases its sign; the twist count keeps it.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The square hides sign and the twist count restores it. Find a matched signed control rather than importing the Frobenius arithmetic.  
**Source scope:** Up is a representative of a conjugacy class, not a physical inner product or time evolution; nothing here bears on rank or on the Birch–Swinnerton-Dyer conjecture.


**B199 | One wall where the trace form vanishes: the spinning key, critical damping, the ISCO.**  
Atlas grade: theorem. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** Equal books need not mark a wall, even in the Atlas's own examples. A matched score pair is not a valid exclusion.  
**Source scope:** Equal books on a graph are not the wall: σz and σx on one edge have E⁻ = E⁺ = 4 and four distinct eigenvalues. At a finite tolerance an underdamped response can finish first.


**B200 | Koide’s relation is the balance of the centered books on one plane.**  
Atlas grade: derived. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The balance reformulates Koide after several choices. Keep numerical coincidences out of claims about ruler scaling.  
**Source scope:** This is a conditional reformulation, not a derivation: generator, shift, resource and objective are all assumptions. Full dephasing gives ρ = ⅓ for every triple, and running masses are a different object.



### Cards B201–B212

**B201 | Along the relaxation flow both books fall, and the total drained is the departure from normality.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** Both books fall along one flow while the flow leaves the initial graph class. An iteration must not silently replace the problem whose candidates it deletes.  
**Source scope:** The flow leaves the graph class with unitary edges at once; it does not force E⁻ = E⁺, select a wall, or bound physical transient gain.


**B202 | Both books are blind to which way an edge runs; the resolvent is not.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The same norm summaries survive reversal while a directional response does not. Let the ruler send its record from each end, and compare before pooling.  
**Source scope:** The books are not a transfer measurement; reciprocity and its breaking are read from the resolvent or the response.


**B203 | The book ratios fix the route; the signs fix the endpoint.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Route length forgets signed endpoint displacement. A ladder of absolute gap changes cannot replace the clock that records where each mark landed.  
**Source scope:** Full absolute book pairs carry more than the ratios: for positive vertices they fix the path up to the stated exchanges.


**B204 | The boundary sets the sign of the offset: it flips when the two residuals trade places.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** The new endpoint factor adds to a retained interior ledger. Invent a boundary increment reader and test it holding the old prefix record fixed.  
**Source scope:** Without protection the interior offset τB carries over; the identity still holds but the sign is shared.


**B205 | Rice–Mele and Kitaev are opposite chains for the self-dual mode.**  
Atlas grade: measured. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** A boundary parity effect and an asymptotic doubled mode are not the same phenomenon. Long-run protection cannot be assigned from a few parity examples.  
**Source scope:** Only the doubled (Nambu) form of the Kitaev log-odds is computed here; its many-body version is open.


**B206 | Three overlaps of two subspaces, and the books see only the first.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Even exact pairwise overlaps can miss a loop phase. Test whether conditioning on pairs still leaves two disagreeing histories with the same recorded data.  
**Source scope:** The first k power sums Tr(PR)j fix every ca, so the hierarchy is complete at that order; the books stop at j = 1.


**B207 | The doubled Schwarzschild slice reads as the two books of one scalar edge.**  
Atlas grade: reading. **Disposition:** Outside this target (source-specific, no ruler law).  
**Erdős reading:** The doubled slice shares algebra with a scalar edge; there is no identification of the two geometries. This is the right standard for imaginative ruler links.  
**Source scope:** A doubled metric is not a field on a graph: no Penrose-type inequality follows, and no identification of the geometries is made.


**B208 | A record moves no faster than twice the square root of the weight.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Only the velocity component along a projected gradient affects the offset at first order. A fresh ruler reader should ask which allowed edit the clock actually notices, not just how close any wall is.  
**Source scope:** Drop orthogonality (P ≠ P*) and the bound fails — B210 measures where. Equality is a separate question (B209).

- **Embedded AU | The audit's derivation:** Derived here; the identity is the Gram determinant ||Ṗ||²||T||² − ⟨Ṗ,T⟩², whose 2×2 case is WPMK’s printed gap formula. **Transfer check:** Distinguish amplitude of a score from the edits that actually affect it.

**B209 | The bound is tight exactly when the velocity lies along the projected gradient.**  
Atlas grade: theorem. **Disposition:** Ordered returns / next placement.  
**Erdős reading:** Identical static data can leave alignment undecided. Search for matched ruler snapshots with different responses to a common next edit.  
**Source scope:** The data determine the ratio when the data-fibre carries a single value: v_z = 0 (transverse), nu = 1/2, maximal coupling g = |v|^2, or a fibre with only one admissible branch. They do not in general — and an oblique H is not automatically a failure: with v = (1,0,1) at nu = 3/4, g = 1 both fibre states give R = 2/3. At n >= 3 failure is generic but not universal (transverse H at nu = 1/4 gives R = (4g - |chi|^2)/(3g) for every state). All statements need g > 0, 0 < nu < 1 and H Hermitian.

- **Embedded AU | The audit's derivation:** B60’s statement for the geometric tensor, carried to the offset: saturation diagnoses alignment, not a count of data. **Transfer check:** Look for a same-snapshot, opposite-next-response pair before trusting a scalar to rank moves.

**B210 | Without self-adjointness the bound fails, and S stops being a norm.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The old bound fails when the model drops orthogonality, and the repair projects onto the whole allowed velocity space. Re-derive the validity of any new ruler certificate from the admissible moves.  
**Source scope:** Sharp off the locus but not computable from the census; the best C-only repair is K ≤ ‖[C(I−C)]⁻¹‖F², valid and loose. On the orthogonal locus K = 2S and the two agree; in the family P(c,b) with b REAL the exact constant is K = (b⁴+t²)/(t²Δ). For complex b that form fails — it can exceed ‖F‖² — and the repair is β = |b|² in place of b².

- **Embedded AU | The audit's derivation:** B23’s statement for the geometric tensor, carried to the offset, with the sharp constant and the extremal witness. **Transfer check:** Retest any inequality after widening the allowed row or candidate class, not on the original ensemble only.

**B211 | Off the orthogonal locus the census has no quarter bound, and an eigenvalue is not a level.**  
Atlas grade: theorem. **Disposition:** Finite certificate / S8 capacity.  
**Erdős reading:** The algebraic census survives opening but its quarter bound and geometric level count do not. A histogram of returns isn't a census of independent obstructions.  
**Source scope:** Sharp as stated: every λ is attained by the dilation C(A) for arbitrary A, so no further restriction exists. On the orthogonal locus λ ∈ [0,¼] and the wall chart of B124 applies.

- **Embedded AU | The audit's derivation:** The range statement behind Thm 4.1: the census survives opening, but only as a statement about algebraic multiplicity, and the boundary coordinate is not confined to the disk. **Transfer check:** Count algebraic multiplicity, distinct pair addresses, and independent restrictions separately.

**B212 | One system’s budget is many systems’ law: copies compose, and the record is priced.**  
Atlas grade: theorem. **Disposition:** Composition / finite-record budget; audit the hypotheses.  
**Erdős reading:** Before composing bounds, write the exact composition. For ordered disjoint blocks L and R and positive d, the multiplicity of d in their union is m_L(d)+m_R(d)+m_cross(d). Two individually valid blocks can still compete for the same distance, so their Sidon capacities do not add or multiply. Do not use a square-root noise envelope without a null model that licenses it.  
**Source scope:** Stated for identical copies. For copies that are merely isomorphic the recursion survives and the order does not: a group order is not the product of its parts’ orders.

- **Embedded AU | The audit's derivation:** The composition identities are the standard laws of direct sums, tensor products and wreath products and are not claimed as new. What is claimed is that these three and the finite-record pair are one card, which is where eight readers stopped. **Transfer check:** The standard composition identities do not supply a concentration theorem for correlated records. Apply the exact cross-pair term to rulers and demonstrate the null law separately.


