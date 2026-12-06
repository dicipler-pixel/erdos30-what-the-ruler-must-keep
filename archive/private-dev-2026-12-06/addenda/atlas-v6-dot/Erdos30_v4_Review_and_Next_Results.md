# What the Ruler Must Keep: v4 review and new results

**Review of Jeromie Beasley's `erdos30_ruler_v4.html` (5 December 2026).** Source SHA-256: `e5b9d68637167351216f4ce8f20b3d6ad715f3fc00fbfa13557d17695a66bbc0`. The original is unchanged. This is a separate research note, not a publication or a Lean certification.

**Verdict.** The strongest result in v4 is that collision labels and the fixed tick survive where pooled readings fail. That holds up under replay. I would revise before archival publication: there is an overstatement about the random baseline, an unqualified bound that contradicts the Singer construction, and a new chamber result to cite. The work below advances the Singer construction side and makes the ruler-wall side quantitative. It does not improve the Erdős #30 exponent.

## 1. Push the fixed-point gap past the v4 table

I generated the trace-zero sets by exact polynomial arithmetic and checked the full set of nonzero directed differences (not a random sample). I used the original signed order on the circle. A class here is an orbit of units under multiplication by 2 and by −1. This quotient preserves gap lengths *and* whether the gap contains 0: doubling fixes the set, and reflection fixes the address 0. It is not a quotient by arbitrary translations.

| q | Classes | Units | Least largest gap | Largest gap | Largest gap through 0 |
|---:|---:|---:|---:|---:|---:|
| 16 | 6 | 144 | 44 | 72 | 72 |
| 32 | 30 | 900 | 76 | 198 | 198 |
| 64 | 72 | 2,592 | 185 | 568 | 568 |
| 128 | 336 | 14,112 | 464 | 1,438 | 1,438 |
| 256 | 720 | 34,560 | 990 | 3,454 | 3,454 |
| 512 | 4,864 | 262,656 | 2,202 | 9,968 | 9,968 |
| 1,024 | 9,900 | 594,000 | 4,895 | 22,134 | 22,134 |
| 2,048 | 54,498 | 3,596,868 | 10,749 | 59,724 | 59,724 |
| 4,096 | 139,968 | 10,077,696 | 23,553 | 112,664 | 112,664 |
| 8,192 | 728,208 | 56,800,224 | not computed | 260,834 | 260,834 |

At **q = 4,096**, the open marker in v4 is now independently reproduced as a full dilate maximum. Primitive polynomial `0x1000000801` ($x^{36}+x^{11}+1$), generator $x$, unit **477079**, endpoints **−55,933 and 56,731** in the signed chart around 0. All 72 maximizing units have the maximum through 0. The anchored gap is an exact way to find the champion at this size. It is not a good binary test for whether an arbitrary dilate has its largest gap there: only 757,080 of 10,077,696 units do.

At **q = 8,192**, polynomial `0x8000000011` ($x^{39}+x^4+1$), generator $x$, unit **751797**, gives the anchored gap **−70,631 to 190,203** modulo **67,117,057**. Cutting at that gap gives **8,193 marks in 66,856,224 sites**, an excess of **16.43446** over the square root. A separate all-gap scan using aligned bins confirms 260,834 as the full dilate maximum: all 78 maximizing units have the gap through 0. This is a finite construction, not a record claim against arbitrary rulers. At the rounded logarithmic window sizes, direct full sorting gives 110,193 empty starts at q = 4,096 (r = 34,071) and 254,090 at q = 8,192 (r = 73,818). The ratio $G/((v/k)\log k)$ is 3.533 here, against 3.307 at q = 4,096 and 3.824 at q = 2,048: no monotone growth law in those three points.

**Exact location rule.** Write the gap through 0 as $(-b,a)$ with $a,b>0$. Both endpoints have odd signed magnitude: if, e.g., $a$ were even, $a/2$ would be a mark by $2D=D$ and would lie inside the gap. So its length $a+b$ is even. Its half-sized sister gap is at $((v-b)/2,(v+a)/2)$, on the opposite side of 0. This uses the ordered addresses, not the histogram. It gives a necessary companion to any proposed anchored gap, not a proof that such a long gap must exist. Example: at q = 4,096 the observed gap forces gaps 56,332, 28,166 and 14,083. The anchor optimization is exact and sort-free: while visiting the marks, the two current endpoint distances are upper bounds on their final values; abandon a multiplier as soon as their sum cannot beat the incumbent.

## 2. A stronger universal floor (extends Theorem 4.5)

**Claim.** Every cyclic planar difference set of order $q$ has largest gap
```text
G >= (3/2)q + (1/(2 sqrt(2))) sqrt(q) - O(q^(1/4)).
```
The coefficient of the square-root term is **0.353553…**, up from **1/3** in v4. The error term here is larger. Use the maximum of the two bounds at finite q. Neither result gives an unbounded ratio G/q.

**Proof.** Fix $1\le L<v$. Let $s$ be the number of cyclic gaps of length at most $L$, with at least one longer gap. The short gaps split into runs. Each of the directed lengths $1,\dots,L$ occurs exactly once and is supplied by an arc entirely within one such run. Lift a run from the circle to the line. Let $H$ be any integer upper bound on $h(L+1)-1$. Then an arc of length at most $L$ has rank at most $H$: rank $i$ means its endpoints have $i-1$ intervening marks, so the arc holds $i+1$ marks in an interval of $L+1$ integers. Those marks form an ordinary Sidon set.

In a run of $t$ gaps there are at most $\max(t+1-i,0)$ candidates of rank $i$. At each rank, summing over separate runs cannot exceed putting all $s$ gaps in one run. Thus, writing $b=\min(H,s)$,
```text
L <= sum_{i=1..b} (s+1-i) = b*s - b*(b-1)/2.
```
This is the new restriction. The old triangle count allows every pair in the run to supply a short distance, regardless of how much room that would require.

For an elementary bound on $H$, if $n$ marks lie in span $L$, take all distances of ranks $1$ to $t<n$. There are $M=tn-t(t+1)/2$ distinct integers. Their sum is at least $M(M+1)/2$ and at most $L t(t+1)/2$, since each individual gap gets counted at most $1+\cdots+t$ times. With $t\asymp L^{1/4}$ this gives $H\le\sqrt L+O(L^{1/4})$. We may choose an upper bound of this asymptotic size. The crude triangle count already gives $s\ge\sqrt{2L}-O(1)$, so $b=H$ for sufficiently large $L$. Rearrangement gives $s\ge(3/2)\sqrt L-O(L^{1/4})$. If all gaps are short, there are $k$ of them and the same asymptotic lower estimate holds in the range $L=O(q)$ used below.

It follows that the $j$-th smallest gap is at most $(4/9)j^2+O(j^{3/2})$ for $j=O(\sqrt q)$. (Choose $L=(4/9)j^2+Cj^{3/2}$ with a sufficiently large absolute $C$.) Sum the first $s=\lfloor3\sqrt q/(2\sqrt2)\rfloor$ gaps using that estimate. The remaining $k-s$ gaps are distinct, so their sum is at most $(k-s)G-\binom{k-s}{2}$. All gaps sum to $q^2+q+1$. For $s=t\sqrt q+O(1)$ the resulting square-root coefficient is $t/2-(4/27)t^3$; its maximum is $1/(2\sqrt2)$ at $t=3/(2\sqrt2)$. The summed error divided by $k-s$ is $O(q^{1/4})$.

**Finite check.** With the elementary integer bound on $H$, the calculated floor stays the same through q = 1,024 at the tested powers of 2 and rises from **3,088 to 3,089** at q = 2,048. It ties again at 4,096 and 8,192. The actual minimum largest gap at q = 2,048 is 10,749. The gain is a genuine restriction on every planar set, but a modest numerical advance. A promising next constraint is to count the same labelled suppliers at lengths $L$ and $2L$ jointly rather than tightening this one-window bound by itself.

## 3. One exact coefficient, and where that shortcut breaks (extends §5)

Suppose $v$ is prime, the mark set is doubling-fixed, and $q$ is known. Let $F_i=\sum_{x\in D}\zeta^{-ix}$ with $\zeta$ a specified primitive root in characteristic zero. Paper v4 proves $B_1=qF_1$. One exact algebraic value of $B_1$ then determines the **entire anchored mask**. To see this, two equal $F_1$'s give a difference of indicator polynomials of degree at most $v-1$ vanishing at $\zeta^{-1}$. It must be a constant multiple of $1+X+\cdots+X^{v-1}$. The two masks have equal sizes, so evaluating that difference at 1 forces the constant to be zero. This is not a one-number, low-precision compression result: the one algebraic value can carry a long coefficient vector.

**Breaker.** At q = 512, v = 262657 is prime. Reduce into $\mathrm{GF}(2626571)$ with Fourier multiplier $\zeta^{-1}=1024$ of order $v$, using the trace field `0x8000027`. Over all **9,728** doubling classes (now reflections kept separate), one coefficient gives **9,718** distinct values: ten colliding pairs. In one such pair:

| Unit | B₁ mod p | B₂ mod p | Largest gap | Empty starts at r=3,196 |
|---:|---:|---:|---:|---:|
| 21 | 690649 | 580201 | 3832 | 998 |
| 37893 | 690649 | 1188034 | 2908 | 0 |

$B_2=F_2F_1F_{-3}$ splits all ten collisions in this field, in this fixed catalogue. This does **not** replace the orbit-tree theorem, which constructs a field-uniform decoding. It gives a smaller addressed fingerprint for a known finite family and an exact example of what the cheapest first reading loses.

## 4. Put a price on crossing a wall (extends §9)

Keep all marks ordered and labelled. In this section “rank” means **ordinal position among the positive differences sorted by length**, not a span's number of gaps (§2.2 uses “rank” in that other sense). For each adjacent gap $g_i$ let $\rho_i$ be its ordinal rank. Define
```text
R = sum of ranks of adjacent gaps; S = sum of (g_i - rho_i).
```
For an integer Sidon ruler $S\ge0$ and $D=R+S$. Each summand in $S$ counts the missing positive lengths below that gap. For two rulers, let $n_-$ and $n_+$ count reversed comparisons between a labelled adjacent gap and a labelled non-adjacent distance, with the gap dropping or rising in the order, respectively. The comparisons between two adjacent gaps cancel out. All other comparisons make no contribution. Therefore exactly
```text
D_new - D_old = n_+ - n_- + S_new - S_old.
```
This is a signed wall ledger, not a fitted tensor or an IQGT.

For a largest-gap cut of a planar set, $S=0$. All lengths below the removed gap occur as ordinary distances: otherwise the supplier wraps across the cut and the corresponding ordinary distance is larger than the span. The retained adjacent gaps are all shorter than the removed gap (distinctness). So every retained gap's rank equals its length. This prefix observation is also the basis of the [Ma–Zhang chamber result](https://github.com/the-omega-institute/trureturing/blob/aba9b95b774db113ead4c671818f8d73324902de/Blueprint/D5/S3/Geometry/FiniteGeometry/NotikSingerChamber.md), answering [Notik's conjecture](https://arxiv.org/abs/2611.22656): a largest-gap cut is the unique shortest point in its **unit-separated** chamber. Mere strict order with no unit separation does not imply this, since real rulers can be scaled. From the signed identity, saving $s$ ticks from a largest-gap cut requires at least $s$ net downward gap-versus-distance reversals. If the endpoint is another largest-gap cut, the net count is exactly the saving.

**Replays.** At q = 16 the unit-29 cut (229) to unit-11 cut (201) saves 28 ticks with 1,237 reversed labelled comparisons. Only 90 downward against 62 upward directly count in the rank ledger. In the span-40 triple and its half-tick route all label orders agree and $S=5$ at both endpoints. For the exact eight-mark detour $38\to39\to38\to37$, the signed ledger reads:

| Move | R old→new | S old→new | Down/up among gap-vs-other comparisons | All reversed comparisons |
|---|---|---|---|---:|
| 38→39 | 34→33 | 4→6 | 2/1 | 4 |
| 39→38 | 33→33 | 6→5 | 0/0 | 2 |
| 38→37 | 33→34 | 5→3 | 0/1 | 1 |

The last move shortens **despite raising the adjacent-gap rank sum**. That is the breaker for ranking arbitrary moves by signed wall count alone: watch the missing-length slack too. With cap 38 this start has no legal one-, two- or three-mark unit neighbor at all (origin fixed, tail counted). The three-edge detour is real, and the result does not imply that moving uphill helps every ruler.

## 5. Corrections and audit ledger for v4

| Place | Evidence and finding | Edit / boundary |
|---|---|---|
| Abstract, §2.4, Plate 1 | The v4 finite diameter certificate and the earlier asymptotic conversions are different statements. “Best explicit on 112≤k≤3216” is not a literature theorem. The row “1.8856190, no threshold” conflicts with the effective threshold given above and is not justified by that table. | Remove “no threshold,” write the actual N-domain and additive term, then compare exact pointwise integer bounds on overlapping domains. Until that is replayed, replace the headline with “replayed certificate; see range and comparisons in §2.4.” |
| §1.1 and Plate 2 | The report says every checked gap beats the random model; the actual ratios at q=16,32,64,128 are .862,.827,.983,.998. q=4,096 and 8,192 do not establish a monotone increase. | Say where the measured excess starts. State the exact random model and number of independent draws; reflection/doubling copies are not independent draws. |
| §2.2 | Replayed both fourteen-mark false profiles from the raw coordinates, including all 91 cumulative subset floors. At 126 there are seven repeated lengths, all separated by three gap-rank steps; at 125 only 23,89 repeat and both touch an end. | Keep them as exact breakers for the named relaxations, not lower certificates for all larger sizes. The source certificates of all private swarm exclusions were not independently rerun in this audit. |
| §2.3 | The “palette bound” $D\ge(25/24-o(1))k^2$ cannot be a bound on arbitrary true rulers: Singer cuts give infinitely many with $D/k^2\le1+o(1)$. The floor heading is broader than the proof for up to four entries. | State the palette's extra hypotheses inline, or remove that line. Qualify the smoothing floor on every occurrence; attainment by a family does not prove a barrier for all families. |
| §§3–4 | Exact cyclic census re-run; all core v4 rows through 2048 agree, including pooled empty counts and the claimed 0-vs-416 window pair. At its matched start the nonempty control has 13 marks, not simply “nonempty.” | In Theorem 4.5's proof a constituent gap may equal the supplied distance, not always be shorter; say “at most.” The new floor does not replace the finite old one where the latter is stronger. |
| §5 | Recomputed all four specified equal-triple examples. In particular q=256 gives 0 vs 245 empties in both pairs. Fundamental recurrence is sound with nonvanishing Fourier factors. | In §5.4 change “no zero mode” to “no vanishing Fourier coefficient”; the DC coefficient for positive gap lengths is nonzero. Distinguish finite-field reduction, exact cyclotomic values, and truncated real numerics. |
| §6 | Checked the cubic vertex sign pattern and evaluated every cubic candidate on the two q=16 fixtures and all eight dilates in the quoted equal-triple pairs for q=64,128,256. None positive on those fixtures. | No independent LP minimum-order replay through q=2048 from raw moments in this audit; label the 15 as a certificate result from the cited run, not a new check here. The ±466 decimal is not a rigorous pointwise certificate without a roof and error proof. |
| §7 | Indexed exclusion identity and maximum-degree proof checked: each mark is used in at most one unordered plus pair and at most one minus label for fixed nonmark. Greedy selection and union bound are valid in the nontrivial $p<1$ branch; $p=1$ takes all marks. | This is a certificate given a sample of true marks, not a cheap query algorithm. |
| §8 | Every maximizing unit hit the anchor in the replicated v4 range. q=4096 extends the full maximum; q=8192 result above states its search scope. | Distinguish “record held by this finite family” from worldwide novelty. The larger-gap construction says nothing about the upper-bound exponent. |
| §9 | Half-tick and growth witnesses were checked using exact ordered lengths, not screen animation. Direction count proof needs its $m\ge3$ hypothesis in the theorem statement. | State $k\ge4$; distinguish continuous open chambers from unit-separated chambers. Cite Notik/Ma–Zhang in §9. A future opt+3 race cannot draw the proposed seeds at k=10,12: choose occupied shells and keep legal-landings vs collision-repair graphs separate. |
| §§10–13, appendices | Credits and evidence boundaries are useful; keep them. Read the source arguments and paper's receipts; I did not build its archived Lean corpus or fetch the entire private archive. | Keep the Singer experiments separate from the IQGT analogy. Do not imply all appendix certificates are embedded in the HTML. Promote only with an immutable evidence link and a runnable command. |

**Other primary references consulted:** [Carter–O'Bryant–Tao, diameter and distribution](https://arxiv.org/abs/2610.36207); [Umaru, source and Lean statement](https://github.com/hhmm-umr/finite-sidon-upper-bound) (N ≥ 10⁷; not rerun here); [Tao's constants table](https://teorth.github.io/optimizationproblems/) as an index, not certification; [Banakh's original Singer-gap question](https://mathoverflow.net/questions/265085/large-gaps-in-singers-difference-sets); [Rokicki–Dogon construction tables](https://cube20.org/golomb/).

## 6. What to do next

For the construction side: **freeze the addressed rule before the next build.** At q=16,384 test whether the longest anchored gap again attains the full dilate maximum, and report the first off-anchor rival even if it loses. Pair it with the exact half-sized companion, not just a normalized plot. For the ruler side: benchmark address-preserving rank-and-slack against the raw cost on equal candidate budgets, in occupied shells. The signed identity is already proved; prediction is the part still to test.

## Appendix. Exact replay code and receipt

Run in a clean directory containing the original v4 HTML. Save the C++ and Python blocks under the names shown. The C++ uses 64-bit integer arithmetic for field and dilate operations. The modular factor tests pin the primitive element; the anchor runs also check every directed nonzero difference. Full sorting was used through q=4096 and on both large winning units. The q=8192 maximum uses a separate exact bucket method: a gap strictly above the incumbent 260,834 cannot occur inside a single bucket of width 131,072, and every inter-bucket gap is the distance from the last mark of one occupied bucket to the first of the next. The final wrap gap is included. This proves the maximum without sorting every full dial.

```sh
g++ -O3 -std=c++17 ruler_review_replay.cpp -o ruler_review_replay
python3 - <<'PY_INPUT'
import json,re
s=json.loads(re.search(r'const SINGER = (.*);',open('original.html').read())[1])
with open('singer_input','w') as f:
    for q,d in s.items():
        print(q,d['v'],d['r'],d['record_unit'],*d['D'],file=f)
PY_INPUT
./ruler_review_replay v4 < singer_input
./ruler_review_replay anchor4096
./ruler_review_replay anchor8192
./ruler_review_replay full4096
./ruler_review_replay full8192
./ruler_review_replay champions
./ruler_review_replay dump512 > q512_marks.txt
python3 modtest.py
python3 bounds.py
python3 claims.py
python3 geometry.py
```

Full-census columns (through 4096): q, quotient classes, units, least largest gap, maximum, summed empty starts, maximum at zero, maximizing units, maximizing units anchored at zero, units whose own maximum is anchored, gap through zero at the designated unit. The aggregate 4096 line uses r=34072; the direct champion check uses r=34071. This is a one-tick difference in the test window, not in the gap. Runs exited zero. The consolidated v4 driver and q512 trace mask were checked byte-for-byte against the executed individual drivers. Nothing was rounded in any pass/fail decision. Reported ratios and square-root excess are rounded for readability.

### ruler_review_replay.cpp

```cpp
#include <tuple>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using U=uint64_t;
U step(U a,U f){a<<=1;return (a&(1ull<<(63-__builtin_clzll(f))))?a^f:a;}
vector<int> field(int q,int v,U f){

 U Q3=U(q)*q*q; vector<int> D;
 // Compute powers directly by exploiting binary Frobenius, implemented by exact modular multiplication.
 auto mul=[&](U a,U b){U c=0; for(;b;b>>=1,a=step(a,f))if(b&1)c^=a;return c;};
 auto pow=[&](U a,U b){U c=1;for(;b;b>>=1,a=mul(a,a))if(b&1)c=mul(c,a);return c;};
 assert(pow(2,Q3-1)==1);
 U n=Q3-1;for(U p=2;p*p<=n;p+=(p==2?1:2))if(n%p==0){assert(pow(2,(Q3-1)/p)!=1);while(n%p==0)n/=p;}
 if(n>1)assert(pow(2,(Q3-1)/n)!=1);
 U a=1,b=1,c=1,w=pow(2,q),z=pow(2,U(q)*q);
 for(int j=0;j<v;j++,a=step(a,f),b=mul(b,w),c=mul(c,z))if(!(a^b^c))D.push_back(j);
 return D;
}
void census(int q,int v,int r,int unit,vector<int> D){
 assert(D.size()==q+1&& D[0]>0);
 vector<bool> seen(v); for(int b:D)for(int a:D)if(a!=b){int d=(a-b+v)%v;assert(!seen[d]);seen[d]=1;}
 assert(count(seen.begin(),seen.end(),true)==v-1);
 for(int a:D) assert(binary_search(D.begin(),D.end(),2*a%v));
 fill(seen.begin(),seen.end(),false);
 vector<int> d(D.size());
 long long classes=0,units=0,empty=0,maxcount=0,centralmaxcount=0,centralrank=0;
 int mx=0,mn=v,fixmax=0,chosen=0;
 for(int u=1;u<v;u++){
  if(seen[u]||gcd(u,v)!=1)continue;
  int w=u, orbit=0;do{
   if(!seen[w]){seen[w]=1;orbit++;}
   if(!seen[v-w]){seen[v-w]=1;orbit++;}
   w=2*w%v;
  }while(w!=u);
  units+=orbit;classes++;
  for(size_t i=0;i<D.size();i++)d[i]=U(D[i])*u%v;
  sort(d.begin(),d.end());
  int g0=v+d.front()-d.back(), g=g0;
  assert(d.front()%2==1 && (v-d.back())%2==1);
  bool twin=false; long long e=max(0,g0-r);
  for(size_t i=1;i<d.size();i++){
    int x=d[i]-d[i-1]; g=max(g,x);e+=max(0,x-r);
    if(2*x==g0) twin=true;
  }
  assert(twin);
  centralrank+=orbit*(g==g0);
  fixmax=max(fixmax,g0);mn=min(mn,g);empty+=orbit*e;
  if(g>mx){mx=g;maxcount=centralmaxcount=0;}
  if(g==mx){maxcount+=orbit;if(g==g0)centralmaxcount+=orbit;}
 }
 assert(gcd(unit,v)==1);
 for(size_t i=0;i<D.size();i++) d[i]=U(D[i])*unit%v;
 sort(d.begin(),d.end()); chosen=v+d.front()-d.back();
 cout<<q<<" "<<classes<<" "<<units<<" "<<mn<<" "<<mx<<" "<<empty<<" "<<fixmax<<" "<<maxcount<<" "<<centralmaxcount<<" "<<centralrank<<" "<<chosen<<endl;
 if(q==512) for(int u:{515,1229}){
  for(size_t i=0;i<D.size();i++)d[i]=U(D[i])*u%v;
  sort(d.begin(),d.end());
  int G=0,E=0,adj=-1; for(int i=0;i<=q;i++){
   int x=(i==q?d[0]+v:d[i+1])-d[i]; G=max(G,x); E+=max(0,x-r); if(x==1)adj=d[i];
  }
  int A=(adj+32706)%v, occ=0, rad=v;
  for(int b:d){int s=(b-adj+v)%v; if(s>1)rad=min(rad,min(s,v-s)); if((b-A+v)%v<r)occ++;}
  cerr<<"PAIR "<<u<<" "<<G<<" "<<E<<" "<<adj<<" "<<A<<" "<<occ<<" "<<rad<<"\n";
 }
}

#include <array>
#include <string>
void v4(){
 for(int q,v,r,u;cin>>q>>v>>r>>u;){vector<int>D(q+1);for(int& x:D)cin>>x;census(q,v,r,u,D);}
 for(auto [q,f,u,r]:vector<tuple<int,U,int,int>>{{512,0x8000027,2753,3196},{1024,0x40000053,18079,7099},{2048,0x200002001ull,119433,15617}}){
  int v=q*q+q+1;auto D=field(q,v,f);census(q,v,r,u,D);
 }
}
void anchored(int q){
 int v=q*q+q+1;
 U f=q==8192?0x8000000011ull:0x1000000801ull;
 auto D=field(q,v,f);
 assert(D.size()==q+1&&D.front()>0);
 vector<bool> seen(v);
 for(int b:D)for(int a:D)if(a!=b){int d=(a-b+v)%v;assert(!seen[d]);seen[d]=1;}
 assert(count(seen.begin(),seen.end(),true)==v-1);fill(seen.begin(),seen.end(),false);
 for(int a:D)assert(binary_search(D.begin(),D.end(),2*a%v));
 int best=0, win=0, sidea=0, sideb=0, reps=0;long long units=0;
 for(int u=1;u<v;u++)if(!seen[u]&&gcd(u,v)==1){
  int w=u;do{if(!seen[w]){seen[w]=1;units++;}if(!seen[v-w]){seen[v-w]=1;units++;}w=2*w%v;}while(w!=u);
  reps++;int a=v,b=v;
  for(int g:D){int x=U(u)*g%v;a=min(a,x);b=min(b,v-x);if(a+b<=best)break;}
  if(a+b>best){best=a+b;win=u;sidea=a;sideb=b;cerr<<best<<" "<<win<<endl;}
 }
 cout<<q<<" reps "<<reps<<" units "<<units<<" best central "<<best<<" unit "<<win<<" endpoints "<<-sideb<<" "<<sidea<<endl;
}
void buckets(){
 constexpr int q=8192,v=q*q+q+1, shift=17,n=(v-1>>shift)+1;
 auto D=field(q,v,(1ull<<39)|(1ull<<4)|1);
 assert(D.size()==q+1 && D.front()>0);
 vector<bool> seen(v);
 int best=260834, winning=751797, countBest=0, countCentralBest=0;
 array<int,n> l,h;
 long long reps=0,units=0;
 for(int u=1;u<v;u++)if(!seen[u]&&gcd(u,v)==1){
  int w=u, size=0;do{if(!seen[w]){seen[w]=1;size++;}if(!seen[v-w]){seen[v-w]=1;size++;}w=2*w%v;}while(w!=u);
  reps++; units+=size;
  l.fill(v); h.fill(-1);
  for(int a:D){int x=U(u)*a%v,i=x>>shift;l[i]=min(l[i],x);h[i]=max(h[i],x);}
  int first=-1, last=-1, hi=0, left=0, right=0;
  for(int i=0;i<n;i++)if(h[i]>=0){
   if(first<0)first=l[i];
   else if(l[i]-last>hi){hi=l[i]-last;left=last;right=l[i];}
   last=h[i];
  }
  int central=v+first-last;
  if(central>hi){hi=central;left=last;right=first;}
  if(hi>best){best=hi;winning=u;countBest=countCentralBest=0;cerr<<best<<" "<<winning<<" "<<left<<" "<<right<<endl;}
  if(hi==best){countBest+=size; if(hi==central)countCentralBest+=size;}
 }
 cout<<q<<" reps "<<reps<<" units "<<units<<" global "<<best<<" unit "<<winning<<" ties "<<countBest<<" anchored ties "<<countCentralBest<<endl;
}
void champions(){for(auto [q,f,u,r,expected]:vector<tuple<int,U,int,int,int>>{{4096,0x1000000801ull,477079,34071,112664},{8192,0x8000000011ull,751797,73818,260834}}){
  int v=q*q+q+1;auto d=field(q,v,f);assert(d.size()==q+1);for(int &a:d)a=U(a)*u%v;sort(d.begin(),d.end());
  vector<int> gaps;long long E=0;
  for(int i=0;i<=q;i++){int g=(i==q?d[0]+v:d[i+1])-d[i];gaps.push_back(g);E+=max(0,g-r);}
  sort(gaps.rbegin(),gaps.rend());assert(gaps.front()==expected);assert(gaps.front()==v+d.front()-d.back());
  cout<<q<<" modulus "<<v<<" top3 "<<gaps[0]<<" "<<gaps[1]<<" "<<gaps[2]<<" r "<<r<<" empty "<<E<<" N "<<v+1-expected<<endl;
}}
int main(int argc,char**argv){
 string mode=argc>1?argv[1]:"v4";
 if(mode=="v4")v4();
 else if(mode=="anchor4096")anchored(4096);
 else if(mode=="anchor8192")anchored(8192);
 else if(mode=="full4096")census(4096,16781313,34072,477079,field(4096,16781313,0x1000000801ull));
 else if(mode=="full8192")buckets();
 else if(mode=="champions")champions();
 else if(mode=="dump512"){auto d=field(512,262657,0x8000027);for(int a:d)cout<<a<<" ";cout<<endl;}
 else return 1;
}
```

### modtest.py

```python
from math import isqrt
from collections import defaultdict
v=262657;q=512
prime=lambda x:x>=2 and all(x%d for d in range(2,isqrt(x)+1))
assert prime(v)
p=next(m*v+1 for m in range(2,500,2) if prime(m*v+1))
w=next(pow(g,(p-1)//v,p) for g in range(2,p) if pow(g,(p-1)//v,p)!=1)
D=list(map(int,open('q512_marks.txt').read().split()))
W=[1]
for j in range(1,v): W.append(W[-1]*w%p)
seen=set();values=defaultdict(list)
for u in range(1,v):
 if u in seen:continue
 w0=u
 while w0 not in seen:seen.add(w0); w0=2*w0%v
 values[sum(W[d*u%v] for d in D)*q%p].append(u)
pairs=[]
for b,us in values.items():
 if len(us)>1:
  row=[]
  for u in us:
   d=sorted(x*u%v for x in D);gs=[y-x for x,y in zip(d,d[1:]+[d[0]+v])]
   row.append((u,max(gs),sum(max(0,g-3196) for g in gs)))
  pairs.append((b,row))
print(p,w,len(values),len(pairs),pairs[:4])
print('different gaps',next((b,row) for b,row in pairs if len({x[1] for x in row})>1))
def b2(u):
    f1=sum(W[d*u%v] for d in D)%p
    fm3=sum(W[-3*d*u%v] for d in D)%p
    return f1*f1*fm3%p
print('collisions split by B2',sum(len({b2(u) for u,_,_ in row})==len(row) for _,row in pairs))
print('explicit split',[(u,b2(u)) for u in (21,37893)])
```

### bounds.py

```python
from math import isqrt,comb
def choose2(x):return x*(x-1)//2
def ceil(a,b):return -((-a)//b)
def local(L):
    n=(1+isqrt(1+8*L))//2
    for t in range(1,min(n,2*isqrt(isqrt(L))+4)):
        m=(isqrt(1+4*L*t*(t+1))-1)//2
        n=min(n,max(t,(m+t*(t+1)//2)//t))
    return n-1
def pair_capacity(s,H):
    h=min(s,H);return h*s-h*(h-1)//2
def best(q):
    v=q*q+q+1;k=q+1;S=B=0;ans=[0,0]; arg=[0,0]
    for j in range(1,min(k,4*isqrt(q)+12)):
        old=1+choose2(j)
        # Test shorter lengths; no monotonicity assumption about computed H.
        # Near-optimal s is about sqrt(q), so this loop only needs small L.
        low=1+choose2(j-1)
        L=next((L for L in range(max(1,old//2),old+1) if pair_capacity(j-1,local(L))<L),old)
        S+=old;B+=L
        a=k-j
        for i,z in enumerate((S,B)):
            w=ceil(v-z+choose2(a),a)
            if w>ans[i]:ans[i]=w;arg[i]=j
    return ans,arg
if __name__=='__main__':
    for q in (16,32,64,128,256,512,1024,2048,4096,8192):
        print(q,*best(q),flush=True)
```

### claims.py

```python
from math import comb
from collections import defaultdict
import json,re
S=json.loads(re.search(r'const SINGER = (.*);',open('original.html').read())[1])
def counts(q,u):
 s=S[str(q)];v,r=s['v'],s['r'];D={u*d%v for d in s['D']};J=sum(i in D for i in range(r));N=[0]*(q+2)
 for a in range(v):N[J]+=1; J+=(a+r)%v in D; J-=a in D
 c=[sum(n*comb(j,i) for j,n in enumerate(N)) for i in range(5)]
 assert c[:3]==[v,(q+1)*r,comb(r,2)]
 assert not any((v-(q+1)*r)*a*(a+1)+(4*a-2)*c[2]-6*c[3]>0 for a in range(2,q+1))
 return c[3],N[0]
for q,A,B in [(64,149,233),(128,795,845),(256,361,745),(256,401,1117),(16,29,11)]:
 print(q,A,counts(q,A),B,counts(q,B))
def duplicates(P):
 d=defaultdict(list)
 for j,x in enumerate(P):
  for i,y in enumerate(P[:j]):d[x-y].append(j-i)
 ordered=sorted(s for s,v in d.items() for _ in v)
 assert all(sum(ordered[:n])>=comb(n+1,2) for n in range(1,len(ordered)+1))
 return {s:ranks for s,ranks in d.items() if len(ranks)>1}
for p in [[0,1,14,30,51,63,74,82,89,99,117,121,123,126],[0,2,14,22,23,39,54,65,84,89,112,118,122,125]]:
 print(p[-1],duplicates(p))
```

### geometry.py

```python
from itertools import combinations,product
from json import loads
import re
def ranks(a):
    d=[(a[j]-a[i],i,j) for i,j in combinations(range(len(a)),2)]
    assert all(x>0 for x,_,_ in d) and len(set(x for x,_,_ in d))==len(d)
    return {(i,j):k for k,(_,i,j) in enumerate(sorted(d),1)}
def reading(a,b):
    p,q=ranks(a),ranks(b)
    m=[(i,i+1) for i in range(len(a)-1)]
    ra,rb=sum(p[x] for x in m),sum(q[x] for x in m)
    neg=pos=0; allw=0
    for x,y in combinations(p,2):
        if (p[x]-p[y])*(q[x]-q[y])<0:
            allw+=1
            if (x in m)!=(y in m):
                if y in m:x,y=y,x
                if q[x]<q[y]:neg+=1
                else:pos+=1
    assert rb-ra==pos-neg
    return (a[-1],b[-1],ra,rb,a[-1]-ra,b[-1]-rb,neg,pos,allw)
A=[0,2,11,12,18,32,37,40];B=[0,2,12,13,18,33,37,40]
def pathcheck(a,b):
    r=ranks(a); assert ranks(b)==r
    x=[2*t for t in a];r0=ranks(x)
    for h in (3,4,3,6,4,6):
        x[h-1]+=1;assert ranks(x)==r0
    assert x==[2*t for t in b]
    def legal(x):
        try:ranks(x);return True
        except AssertionError:return False
    for n in (1,2):
        for I in combinations((2,3,5),n):
            c=a[:]
            for i in I:c[i]+=1
            assert not legal(c)
pathcheck(A,B)
P=[[0,1,9,20,26,33,36,38],[0,1,9,21,26,32,36,39],[0,1,9,21,25,31,36,38],[0,1,9,21,24,31,35,37]]
print('span40 witness',reading(A,B))
print('detour sequence',*[reading(a,b) for a,b in zip(P,P[1:])])
s=loads(re.search(r'const SINGER = (.*);',open('original.html').read())[1])['16']
def cut(u):
    v=s['v'];D=sorted(x*u%v for x in s['D'])
    i=max(range(len(D)),key=lambda i:(D[(i+1)%len(D)]-D[i])%v)
    return sorted((x-D[(i+1)%len(D)])%v for x in D)
a,b=cut(29),cut(11)
print('Singer cuts',a,b,reading(a,b))
print('Singer to reflected',reading(a,[b[-1]-x for x in b[::-1]]))
# Check negative result at cap 38 for the growth witness by exact local enumeration.
for n in range(1,4):
 for ixs in combinations(range(1,8),n):
    for d in product((-1,1),repeat=n):
        a=P[0][:]
        for i,t in zip(ixs,d):a[i]+=t
        if a[-1]>38:continue
        try:ranks(a)
        except AssertionError:continue
        raise AssertionError(a)
```

### Captured census and champion receipt

```text
16 6 144 44 72 1632 72 24 24 120 72
32 30 900 76 198 32580 198 30 30 540 198
64 72 2592 185 568 129996 568 36 36 1116 568
128 336 14112 464 1438 2127216 1438 42 42 4872 1438
256 720 34560 990 3454 8798016 3454 48 48 8688 3454
512 4864 262656 2202 9968 154949544 9968 54 54 47088 9968
1024 9900 594000 4895 22134 652225200 22134 60 60 79860 22134
2048 54498 3596868 10749 59724 8363043744 59724 66 66 363000 59724
PAIR 515 3612 416 228558 261264 0 2020
PAIR 1229 2229 0 228956 261662 13 2012
4096 reps 139968 units 10077696 best central 112664 unit 477079 endpoints -55933 56731
4096 139968 10077696 23553 112664 45098083944 112664 72 72 757080 112664
8192 reps 728208 units 56800224 best central 260834 unit 751797 endpoints -70631 190203
8192 reps 728208 units 56800224 global 260834 unit 751797 ties 78 anchored ties 78
4096 modulus 16781313 top3 112664 56332 39986 r 34071 empty 110193 N 16668650
8192 modulus 67117057 top3 260834 130417 80973 r 73818 empty 254090 N 66856224
```
