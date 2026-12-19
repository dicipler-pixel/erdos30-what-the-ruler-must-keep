# Cap-at-200: hypotheses and an evidence erratum

This is an audit of the coordinator's k=13 cap report, **not a new completed
proof of the cap**. It separates the intended mathematical dependency from the
premise actually written in the Lean source, makes the unresolved finite case
explicit, and supplies reproducible checks for the two issues that are already
concrete.

The coordinator source is `4967a6de` on `openmath-coordinator`. PR #48's
`TwoWindow.lean` is at `d3340fe` and is preserved here byte-for-byte. Those two
sources are not interchangeable evidence.

## Exact hypotheses used below

Normalize a 13-mark set $A$ to contain 0 and its maximum $S$. Require it to be
Sidon (distinct positive pairwise differences) and binding (every integer
$1,\ldots,L$ is realised by some two marks). Its prize-window index is chosen by

$$4(2L+1)^4 \le 81(S+1)^3 < 4(2L+3)^4.$$

The `Covers` property without a Sidon assumption is **not** enough for L1.
A counterexample in which repeats realise every $1,\ldots,L$ does not force the
short-pair difference set to contain exactly one ordered pair for each short value.

### L1, exact short-pair count

Sidonness plus binding makes the short-pair map exact and exhaustive on
$1,\ldots,L$. Consequently exactly $78-L$ pairs are far. This is not an observed
variant property: it is the complete hypothesis needed for this identity.

### L2, two-window bound

Write $a$ for the number of left-window marks ($x\le L$) and $b$ for right-window
marks ($x\ge S-L$). If $S>3L$, those windows do not overlap. All left-right pairs
belong to $F$, as do $(0,m)$ and $(m,S)$ for every mark $m$ squarely between the
windows. Those three families are disjoint and far. Therefore

$$|F| \ge ab+2(13-a-b)=(a-2)(b-2)+22,$$

where $F$ is merely the exhibited subfamily of far pairs. Because 0 and $S$ are
marks, $a,b\ge1$.

Elementary enumeration of the family gives: when $a,b\ge2$, $L\ge57$ already
gives the intended contradiction $21\ge22$. When $a=1$ or $b=1$, the endpoint
argument is *additionally required*. Dropping 0 (after reflection for $b=1$)
leaves 12 nonendpoint marks which still cover every value $1,\ldots,L$. The
restricted Golomb input `no 12-mark Golomb ruler covers [1,48]` supplies the
contradiction once the relevant endpoint has been deleted. This counterfact is
the role played by the committed two-method staircase input.

Counting alone is **not** a valid substitute for that endpoint argument and
there is no universal all-$B$ Golomb hypothesis hiding in the definition of
binding alone: binding sets are Sidon by definition.

## The actual Lean hypothesis is different

The PR's declaration is

```lean
def NoCover12 (c : ℕ) : Prop := ∀ B : Finset ℕ, B.card = 12 →
  ∃ v, 1 ≤ v ∧ v ≤ c ∧ ¬ Realises B v
```

It has no `SidonMarks B` premise. The complete counterexample in
`check_counterexample.py` uses

```text
B = [0, 1, 3, 6, 13, 20, 27, 34, 41, 45, 49, 50]
```

It has 12 marks and 66 pairs. Every value $1,\ldots,48$ is realised; no such
missing value exists. Several differences repeat, so **it is not a Golomb ruler**.
That is deliberate: the formal declaration forgot that restriction.
`receipts/counterexample.out` reproduces the explicit table of repeated
differences and `missing_1_through_48=[]`.

#48 still compiles: it is a conditional theorem taking this proposition as an
argument. The standard axiom list doesn't instantiate it. The externally
promised bridge from the committed staircase to that proposition fails as
stated. A correct repair must add a Sidon predicate to `NoCover12` and prove
Sidonness for the endpoint-erased subset; it need not change the intended
counting proof or refute the actual cap. Such a repair has **not** been
performed in this package.

## The independent 200–204 problem and what is still missing

Exact integer evaluation gives $L=56$ for spans 200–204, $L=57$ for 205–208,
$L=58$ for 209–213, $L=59$ for 214–218, and $L=60$ for 219–223. Every one has
$S>3L$. `check_parameters.py` recomputes that entire table.

At spans 200–204, $L=56$. This has **no counterfactual numerical contradiction by itself**:
$78-56=22$, which is compatible with the count instead of contradicting it.
Additional cases are necessary. At zero slack, the L2 count can force $a=2$ or $b=2$.

The coordinator's sentence that the ``middle plus right`` block consists of 10
marks is off by one. A correct recurrence with the traded endpoint $a=2$ yields
**11 marks**. Its diameter is at most 56. The exact optimum $G(10)=55$ for an
endpoint truncation then forces diameter 56 and both extreme gaps equal to 1;
one can normalize the remainder as $\{0\}\cup(C+1)$ for an oriented optimal
10-mark ruler $C$ of span 55. This is a new analysis of the case, explicitly
labeled new, not a recovered reproduction of the coordinator's program or a
proof that the originally reported 580-element list exists.

The report asserts an enumeration over two optimal 10-mark rulers and 580
candidates, with no admissible result. I found its Markdown report but no
complete source or receipt defining those 580 candidates. To replay that step,
the required evidence is the `L56`/`L55`/`L55b` sources, exact commands, both
ruler inputs and a completeness argument for them, the explicit
admissibility/candidate construction and zero per-span results. Those are
necessary evidence, not optional decoration. No suitable source or receipt is
in supplied main or this coordinator commit. Hence **cap-200 is not promoted
here as replayed**.

### Dependency, not a circular support relation

The intended span-205 theorem shares L1, L2 and the restricted staircase input
with the 200–204 special case. However:

1. #48's conditional theorem does not establish the special L=56 enumeration.
2. The coordinator's claimed 580-candidate step is a separate finite proof, not
   an instance of the theorem in `TwoWindow.lean`.
3. PR #48's particular unrestricted premise is not an admissible discharger of
   the staircase input, so it also cannot be cited as an independent support
   without repair.

The outer range beyond span 223 depends on a different staircase cap; this
package does not claim either 205 argument establishes it. Do not mix these
ranges to make cap-200 stronger than its available proof.

## Correction to the coordinator's span-223 note

UPDATE 9 says that span 223 should have $L=61$ rather than $L=60$. That is
backwards: exact evaluation gives $L=60$, and this cannot be changed to 61.
This optional table correction does not affect the $L\ge57$ contradiction.

## Replay and negative control

Run `./replay.sh` from this folder. It compares fresh `_build/` files with the
committed receipts instead of overwriting receipts. It:

- recomputes the counterexample's complete 66-pair set and reports any missing
  value in 1..48;
- recomputes the exact 24 row window table and the $F(a,b)$ case classifications;
- compiles the unchanged PR source and compares the output with the audited
  compile receipt.

This tests the named checks only. A successful compile is not a discharged
cap proof, and absence of replay sources for the original 580 cases is not
silently turned into a successful search. `SHA256SUMS` pins all supplied files.
No network, package installation, or acceptance of merely declared results is
required.

## Not checked

- No original `L56`/`L55`/`L55b` source, exact 580-candidate definition or zero-result receipt was available, so cap-200 itself is not replayed here.
- The commonly cited Sidon staircase fact still needs its Sidon wrapper in the formal Lean premise; the direct all-$B$ counterexample is not evidence against Golomb covers.
- Pruning soundness of the coordinator's search code and the completeness of the claimed two-ruler list are not re-derived in this addendum.
- No finite exhaustive ${200,\ldots,204}$ admissibility search is supplied, and no repair to the formal endpoint-erasure/Sidon lemma is implemented.
- No `lake build` is claimed. This replay uses `lean` against the project's already built pinned Mathlib.
- These artifacts are audit evidence awaiting independent review, not an independent READY verdict or a commit to main.

## Credit and status

The coordinator's named lanes and commits are used as source material, with
their original citations rather than reassigning them. PR #48's source is
included unchanged; the two small checkers retain only packaging SCRIPT headers.
The counterexample and dependency audit are separately identified checks, not a
new authority or the role of curator.

This package is an errata/dependency assessment. Its limited assertions above
are supported by the receipts; cap-200 itself remains unproved at the intended
independent level here.
