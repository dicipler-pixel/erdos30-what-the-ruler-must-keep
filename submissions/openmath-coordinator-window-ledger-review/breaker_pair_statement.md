# Citable statement — the q=512 ±2,011 breaker pair (Singer dilate family)

**Status: verified result of the Open Math Erdős #30 campaign.** Computed 3–4 December
2026 by seven independent referee lanes plus the coordinator's own re-execution; published
in J. Beasley (with the Open Math disclosure), *Erdős #30 Window Ledger Campaign Review*,
4 December 2026, 18 pp. — see the "Addendum: the aperture strata" section and the
convention record therein. Exact integer arithmetic throughout.

---

Let $q=512$, $v=q^2+q+1=262{,}657$, $k=q+1=513$. Let $D\subset\mathbb{Z}_v$ be the
trace-zero Singer planar difference set
$D=\{\,i \bmod v : \operatorname{Tr}_{\mathrm{GF}(2^{27})/\mathrm{GF}(2^9)}(\alpha^i)=0\,\}$,
where $\alpha$ is a root of the primitive pentanomial
$x^{27}+x^{25}+x^9+x^3+1$ (mask `0xa000209`); planarity — every nonzero residue occurs
exactly once as an ordered difference — is verified exhaustively on all $513^2$
ordered differences. Let $r=\lceil (v/k)\ln k\rceil=3196$. Among the
$\varphi(v)/27=9{,}728$ dilation classes of $D$ (representatives of the
$\langle 2\rangle$-orbits, $2^{27}\equiv 1 \pmod v$), exactly two have raw
empty-window count $\#\{a:\ |(uD)\cap[a,a+r)|=0\}=416$, namely $u=9899$ and
$u=10963$ — each has a single cyclic gap of length $3612=r+416$ and no other gap
$\ge r$ — while $3{,}434$ classes have count $0$ and the class maximum is $8{,}992$
(at $u\in\{23781,26979\}$). The two 416-classes are reflections of each other:
$(-9899)\cdot 10963^{-1}\equiv 2^{12}\pmod v$.

**The breaker pair:** $u_0=28291$ (0 empty windows, max gap $2229$) against
$u_4=9899$ (416). Normalise each mark set so its unique ordered adjacent pair sits at
$(0,1)$ — each dilate has exactly one mark pair at cyclic distance 1, because every
nonzero difference occurs once. Then the two mark sets agree exactly on the offsets
$[-2084,\,2011]$ (4096 consecutive offsets) and first differ at $-2085$ and $+2012$;
for the pair $(28291,10963)$ the agreement is $[-2019,2011]$ with first differences
$-2020$ and $+2012$. Inside the arc both sets contain exactly the two marks $\{0,1\}$:
the "±2,011 agreement" is the overlap of the two clear runs about the unique adjacent
pair. Its length is an extreme-value statistic over the $\binom{9728}{2}\approx4.7\times
10^7$ class pairs — family-wide maximum agreement radius $2019$, attained by the twin
pair $(9899,10963)$ of *equal* window counts, which carries no discriminating content;
the maximum over count-conditioned 0-vs-416 pairs is the $[-2084,2011]$ arc above. The
pair is therefore a genuine resolution threshold for a mark-pattern probe of radius
2011 on this family, and expressly **not** a resolution law: the accompanying
empty-window split is a single-gap fact ($3612$ vs $2229$ against $r=3196$), and the
arc's distinguishing content is two marks out of $262{,}657$.

**Reproduction recipe** (~1 minute, exact integer arithmetic, no floats): (i) build
$\mathrm{GF}(2^{27})=\mathrm{GF}(2)[x]/(x^{27}+x^{25}+x^9+x^3+1)$ and check
$\operatorname{ord}(x)=2^{27}-1=7\cdot73\cdot262657$; (ii) take
$D=\{\,i<v:\ \alpha^i+\alpha^{512i}+\alpha^{512^2 i}=0\,\}$ (trace to the subfield
$\mathrm{GF}(2^9)$), check $|D|=513$ and planarity; (iii) sort the marks of $uD$ for
$u\in\{28291,9899,10963\}$, find each set's unique adjacent pair, subtract its anchor,
and compare the anchored sets offset by offset on $[-2200,2200]$. The counts
416/416/0 are direct sliding-window counts at width 3196 and equal
$\sum_i (g_i-r)^+$ over the cyclic gaps (the raw convention; $\sum_i(g_i-r+1)^+$
gives 417/417/0 and is a different, non-campaign statistic — recorded here because
two independent lanes initially conflated the two).

**Provenance:** pinned convention and all numbers above re-executed by the
coordinator on 4 December 2026 from a from-scratch rebuild (`results/writeup/main.pdf`,
referee records under `.scratch/referee_20261204/` in the project workspace); the
underlying lane reports are `smx933n2i` m2 (accepted, ground truth), m7 and m8
(accepted, arc readings), with the reflection identity supplied by the PI and verified
by the coordinator. Different primitive pentanomials of degree 27 give the same
structural facts (planarity, class census, gap laws), so the statement is independent
of the polynomial choice up to relabelling of multipliers.
