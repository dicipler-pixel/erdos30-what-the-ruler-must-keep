#!/usr/bin/env python3
# SCRIPT: MAKE_CARDS_2026_12_08
"""Write the four new cards in the v5 catalogue schema and check they parse.

The bodies follow the flat convention card_reader.py reads:
  "<grade>. <Name>. <statement> <mechanism> <paragraph> How to cross 1 Carry .. 2 Check ..
   3 Arrive .. Closed when .. Links .."
Run: python3 make_cards_2026-12-08.py OUTPUT.json
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, HERE)
import importlib.util
spec = importlib.util.spec_from_file_location("card_reader", os.path.join(HERE, "card_reader.py"))
_mod = importlib.util.module_from_spec(spec)

CARDS = {
"213": {"src": "L4", "dst": "L4", "grade": "measured", "hero": "The relaxation keeps a witness; pruning may not pick one.",
 "body": """id="B213"> B213 L4 → L4 L4 L4 Census → Census measured The relaxation keeps a witness; pruning may not pick one.
rel_f = { (d,pair) : some completion realises d at that pair, no repeated label } · sound: every label keeps ≥1 pair → 42,841 nodes, 7,146 completions · unsound: each label forced to its Hall-matched pair → 64 nodes, 0 completions
a matching is one witness among the many a completion may induce
A clean completion realises each label at exactly one pair, so the filtered relation holds at every leaf; but which pair is not determined by the relation. Committing the Hall matching asks whether some completion induces that matching, which is strictly stronger than the question the search answers. The 669-fold speedup measures what was discarded, not what was gained.
How to cross 1 Carry a relaxation with an existential witness, plus any matching selected from it. 2 Check that a known-positive family of completions survives every rule: here 7,146 leaves, hash-matched against an independent 63^4 brute force. 3 Arrive a sound rule, or a proof that the rule answers a different question.
Closed when The search is deliberately re-posed as whether a completion induces this matching: the question changes, and then the speed is real.
Links contrasts B108 The same local record can lead to opposite futures. same form as B115 Three distances lose the triangle's orientation.
Why it holds A relation that forgets which witness was used cannot be strengthened by fixing one by fiat."""},

"214": {"src": "L4", "dst": "L4", "grade": "measured", "hero": "A pair is constant when its span is fixed, not when its ends are.",
 "body": """id="B214"> B214 L4 → L4 L4 L4 Census → Census measured A pair is constant when its span is fixed, not when its ends are.
distance(i,j) constant ⇔ no unassigned gap in [i,j) · here 45 pairs inside a fixed block realise 43 labels at the root · nodes under order a,b,c,d: 42,841 by the endpoint test, 40,132 by the span test
in a partially built sequence the observable is a block sum, and determinacy is a property of the block
Both endpoints can be unassigned while every gap between them is fixed, and then the distance is already known and may already collide with another label. Counting only pairs with both endpoints assigned under-reports the constant labels by 43 at the first branching level, and a baseline that under-prunes makes every later comparison meaningless.
How to cross 1 Carry a partial assignment over a sequence whose observables are contiguous-block sums. 2 Check the number of constant labels at the root against an independent enumeration, here 43 from 45 fixed pairs. 3 Arrive a baseline node count that is the rule's own, so that no additional rule helping is a measurable statement.
Closed when The observables are not block sums, or nothing is free.
Links builds on B213 The relaxation keeps a witness; pruning may not pick one. contrasts B104 Silence is certified by finitely many moments.
Why it holds A finite test can look complete and still miss a class of determined objects."""},

"215": {"src": "L4", "dst": "L4", "grade": "theorem", "hero": "When one case is broken, use the bound that covers all cases.",
 "body": """id="B215"> B215 L4 → L4 L4 L4 Census → Census theorem When one case is broken, use the bound that covers all cases.
broken branch m1+m2 = 4u' − (a_k+2−g)/k^{3/2}, a sign error that controls g · replacement m1+m2 ≤ 4u', true in every branch · cost √(8β(α+υ)) → √(8β(α+2υ)), corollary 4−b → 2√6−b · then drop the apparatus: g ≤ (2√2−b)k^{3/2}/γ+2, and 2√2 < 4 recovers 4−b
a case split partitions the hypotheses, so a bound valid on all of it makes the split unnecessary
The defect lived in the sharp identity that separated two cases. The crude inequality costs only υ → 2υ under a square root, which a rescaling optimises back to a valid constant. The second move is stronger: arguing from the ruler and the diameter hypothesis alone, without the WT parametrisation that forced the split, recovers the sharp corollary constant by a route that never creates a broken branch.
How to cross 1 Carry a proof with one unproved branch and the identity that separates it. 2 Check whether a bound valid in all branches exists and what constant it costs, then whether a route to the deliverable exists that never uses the apparatus that forced the split. 3 Arrive the sharp constant, or a weaker one together with the corollary recovered.
Closed when The sharp constant is the deliverable, or the branch is refuted rather than repaired.
Links contrasts B138 Join edges force thickness three (its closed-when line is 'at r = 3 the count proves nothing there'). same form as B16 A direction costs one channel.
Why it holds A parameter that appears only inside a square root can be paid for twice and still leave the conclusion."""},

"216": {"src": "L4", "dst": "L4", "grade": "measured", "hero": "An inversion has a boundary layer.",
 "body": """id="B216"> B216 L4 → L4 L4 L4 Census → Census measured An inversion has a boundary layer.
diam ≥ k² − b k^{3/2} implies |A| ≤ N^{1/2} + (b/2)N^{1/4} + b²/8 only up to a boundary term · k=30, first admissible N=613 gives 29.908 < 30 · k=483, N=213681 gives 482.977 < 483 · at N=10^6 the substituted inequality has a solution, not none
the additive constant is c²/2 in the limit; at each finite k the inverse fails on the boundary integer by O(1) that decays
The diameter bound is a lower bound on N in terms of k. Inverting it asks for the largest k at a given N, and that inverse is a different function whose error is not the reciprocal of the original. The constant is right and the uniform statement is not; a k-independent finite-range argument, here the exact least spans for k ≤ 28, is what covers the boundary.
How to cross 1 Carry an inequality f(k) ≤ N wanted as k ≤ g(N). 2 Check g at the smallest admissible integer N for several k, and at large N: the two ends fail for different reasons. 3 Arrive the boundary layer with its decay, and the finite-range lemma that discharges it.
Closed when The inversion is proved uniform in k, or the boundary is covered by exact data.
Links contrasts B104 Silence is certified by finitely many moments. pairs with B80 The running is measured from two sides, two routes to one number sharing no machinery.
Why it holds An asymptotic statement quantifies over k, and every explicit corollary instantiates k."""},
}

if len(sys.argv) != 2:
    raise SystemExit("supply a new output path")
with open(sys.argv[1], "x", encoding="utf8") as stream:
    json.dump(CARDS, stream, indent=1, ensure_ascii=False)
print("generated atlas_cards_v5_additions_2026-12-08.json", len(CARDS), "cards")

# validate against the reader's own parser
spec.loader.exec_module(_mod)
reader = _mod
bad = 0
for k, c in CARDS.items():
    p = reader.parse(k, c)
    miss = [f for f in ("carry", "check", "arrive", "closed") if not p.get(f)]
    print("B%s  grade=%-9s carry=%d check=%d arrive=%d closed=%d %s"
          % (k, p.get("grade"), len(p.get("carry","")), len(p.get("check","")),
             len(p.get("arrive","")), len(p.get("closed","")), "OK" if not miss else "MISSING "+str(miss)))
    bad += len(miss)
print("cards with a missing schema field:", bad)
sys.exit(1 if bad else 0)
