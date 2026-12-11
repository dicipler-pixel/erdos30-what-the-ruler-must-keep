# Screen protocol (registered before running the screen)

The screen is a trial, not permission to launch a wider search. It will use the
same frozen `units.input` and field polynomial as the 64-dial pilot. The positive
control is outside that sample and outside its timing and cost totals.

For each dial, use the documented rank-stride ordering of the base marks,
`D[(i*(q/2)) mod (q+1)]`, at these fixed stages:

```
256, 1024, 4096, 16384, 32769
```

At every stage, let `B` be the largest non-wrapping parent gap, and let `a`
and `b` be the first and last sampled marks. The wrapping parent is
`A = v + a - b`. Retain only while

```
U = max(B, a-1, v-1-b) >= target.
```

Insertion into a non-wrapping parent splits it into two smaller children.
Insertion into either side of the wrapping parent shrinks, respectively,
`a-1` or `v-1-b`. Thus the bound accounts for children of both kinds of
parent and is nonincreasing under every insertion. It also covers the
singleton case (`B=0`). Because all Singer marks are nonzero, a new nonzero
mark can still lie before `a`. Never reject at equality. No wrapped length is
an off-zero answer. The looser `max(A,B)` is relevant to the joint
anchored/off-zero census, but it is not needed for this off-zero-only screen.

At the complete stage, `U` is exactly the original completed-set bound. Reuse
that stage's sorted array for both the strict non-wrapping gap and the
completed-set value; no additional full projection or sort is counted.

Compare against the largest non-wrapping gap obtained by sorting all 32,769
marks of every one of the same 64 dials. Separately compare the completed-set
bound with `sorted_gap`, which includes the two boundary regions: that helper
is not itself the strict non-wrapping-gap statistic. A retained dial need not
be a hit, but no pruned dial may be a hit. Record residue projections and
sorted-mark inputs, plus wall time for the
screen and direct computation. Report those regions, not field generation or
one algorithm's complexity class. The main benchmark target is 1,200,222.
Validation-only runs use 498,115 (the sampled best) and 498,116 to check the
equality tie and the above-best cutoff. The separate positive control must have
a strict off-zero gap of 600,111, survive at equality and miss at 600,112.
Its completed bound is 1,125,722 and its wrapping parent is 1,200,222; neither
is an off-zero answer. At 600,111 every proper prefix bound must retain it.
A bound can conservatively retain at 600,112 provided the reused full sort
then misses for the strict off-zero objective. That is a permitted false
positive, not a false negative.

The negative control is `{7,12,17,22,25}` modulo 31. Before adding `1`, a bare
non-wrapping-parent bound is 5 while the wrapping parent is 13. The completed
fine bound and the full result after adding `1` are both 6; the wrapped parent
is not an off-zero answer.

A successful test has zero disagreements of the pruning-failure form
"direct off-zero gap at or above the target, but screened out" at every stated
threshold, and strictly fewer
projections and sorted-mark inputs than direct sorting in the main 64-dial
benchmark. If either requirement fails, record the failure and do not expand
to any wider scan. Wall-clock timings are supporting measurements, not a
substitute for either requirement.

## Projection-accounting correction supplied by outside replay

Every prefix is reconstructed and projected afresh; earlier prefixes are not
cached. The actual projection count is therefore the sum of complete prefix
sizes, **1,425,409**, equal to the sorted-mark-input count. It is not the sum
of newly addressed indices, **1,064,961**. The direct baseline projects every
mark of every dial once. This correction changes no pruning rule, frozen input,
or screen-stage schedule.
