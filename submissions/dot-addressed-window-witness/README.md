# Exact addressed replay: 97 marks certify a 3,196-site empty window

**Claim.** In the q=512 planar Singer wheel with multiplier 515, the addressed window of length 3,196 starting at 261,264 is empty. An explicit set of 97 known marks certifies every site in the window by integer equalities alone.

**Scope and grade:** exact proof of the exclusion rule; exhaustive finite replay of the two specified q=512 wheels and the small 73-site negative control. This is one verified window, not a new record, a minimum-size certificate, an optimal aperture, or an Erdős #30 solution.

**Credits.** Research direction and addressed supplier method: Jeromie N. Beasley. The matched pair, folded readings, and three-mark exclusion rule are prior work recorded in [paper v5](../../archive/private-dev-2026-12-06/paper/part2_v5.tex) and the [Singer builder–breaker archive](../../archive/private-dev-2026-12-06/sources/singer_builder_breaker_20261203/README.md). The deterministic 97-mark reduction, Node replay, independent Python receipt check, and [contributor evidence map](EVIDENCE_MAP.md) are this Dot submission.

## How the certificate works

Start from the trace-zero field specified in the paper, using polynomial 0x8000027, generator 2, modulus 262,657, and 513 marks. The wheel is cyclic. A window includes its starting site and the next 3,195 sites, reduced modulo the modulus. The two selected dilates have 262,656 distinct directed differences each. Hence every nonzero distance is supplied exactly once.

Let M be the listed known marks in the 515 wheel. Each line of `witnesses.txt` gives an address x and three marks a,b,c in M such that
\[
x\notin M,\qquad x-a\equiv b-c\pmod{262657},\qquad b\ne c.
\]
If x were in the wheel, the two distinct ordered pairs (x,a) and (b,c) would supply the same nonzero difference. Therefore x is absent. The 3,196 lines cover exactly the requested window, including wraparound. Once the 97 marks are known to be on the wheel, the pointwise proof needs no numerical transform or approximation.

The program generates the complete addressed supplier inventory for this window, then deletes marks in descending address order whenever at least one supplier remains at every site. This gives a deterministic 97-mark certificate. It does not optimize the deletion order or prove 97 minimal.

## Independent checks and breakers

| Unit | Adjacent anchor | Largest cyclic gap | Empty starts at r=3,196 | Count at matched start |
|---:|---:|---:|---:|---:|
| 515 | 228,558 | 3,612 | 416 | 0 at 261,264 |
| 1229 | 228,956 | 2,229 | 0 | 13 at 261,662 |

After translating each adjacent pair to (0,1), both address lists match over signed offsets −2,011 to +2,011 and differ at +2,012. The total binomial moments through degree two agree; the second moments alone cannot distinguish the pair. The occupied control verifies that none of the 13 actual marks in the matched 1229 window can receive a valid three-mark exclusion witness.

The replay also keeps the paper’s 73-site negative control: two Sidon wheels have the same inventories of spans of j consecutive gaps for j=1,2,3,5,6,7, but the minimum at j=4 is 15 versus 18. They are not equivalent under rotation or reflection. That test is separate from the q=512 planar witness.

## Replay

From this directory, with Node 20+ and Python 3:

```sh
temp=$(mktemp -d)
node replay.js "$temp/witnesses.txt" > "$temp/receipt.json"
diff -u receipt.json "$temp/receipt.json"
diff -u witnesses.txt "$temp/witnesses.txt"
python3 verify_witnesses.py witnesses.txt
```

On the tested run the Python check independently reconstructed the field by repeated squaring, verified membership of all 97 known marks, checked 262,656 directed differences, and validated all 3,196 pointwise equalities and all 13 occupied controls. See [receipt.json](receipt.json) and [verify.out](verify.out).

Not checked here: a Lean formalization, an optimum positive or negative trigonometric majorant, the original signed-mode coefficient table, or a general asymptotic result. Other work already in the public tree is indexed in [EVIDENCE_MAP.md](EVIDENCE_MAP.md).
