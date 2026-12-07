#!/bin/bash
# SCRIPT: SAMWISE_PR40_NEGCTL
# Repairs each defect in a scratch copy of the merged folders and reruns check_defects.py; each must FAIL.
# Expects the PR checkout at $B/repo (B=/workspace/erdos30-pr40).
# For each defect, repair it in a scratch copy and check check_defects.py FAILs.
B=/workspace/erdos30-pr40
run() { # name, then python patch code operating in $T/submissions
  T=$(mktemp -d); mkdir -p $T/submissions
  cp -r $B/repo/submissions/{openmath-order-invariant,openmath-split-class-span,openmath-mstar-corrections} $T/submissions/
  (cd $T/submissions && python3 -c "$2")
  out=$(python3 $T/submissions/openmath-mstar-corrections/check_defects.py 2>&1); ec=$?
  echo "$1: exit=$ec $(echo "$out" | grep -E 'confirmed present|RESULT')" | tr '\n' ' '; echo
  rm -rf $T
}
P='import pathlib
def sub(f,a,b):
    p=pathlib.Path(f); s=p.read_text(); assert a in s,(f,a); p.write_text(s.replace(a,b))
'
OI=openmath-order-invariant; S=openmath-split-class-span
run C0-unpatched "$P"
run C1-code "$P
sub('$OI/order_invariant.py','    return max(levels)','    return max(levels) if levels else 1')"
run C1-readme-only "$P
sub('$OI/README.md','equals the maximum over the genuine rulers','equals, when rulers exist, the maximum over the genuine rulers')
sub('$OI/README.md','The identity is proved in general','The identity is proved for nonempty pools')"
run C2 "$P
sub('$OI/receipt.out','bounded by the ruler-to-ruler levels, here 3','reaches 5, beyond the ruler-to-ruler levels 1..3')"
run C3 "$P
sub('$OI/ERRATUM.md','the receipt and the verdict were right','the receipt was right but the verdict carried the same error')"
run C4 "$P
sub('$S/README.md','# No split class below seven marks,','# No split at six or fewer marks through span 60,')"
run C5 "$P
sub('$S/README.md','one carries the difference 3 three times, the other does not','the multisets differ: {8,12} against {14,15}')"
run C6 "$P
sub('$S/receipt.out','m* is undefined','m* = 1 for every set')"
run C7 "$P
sub('$S/README.md','verify.out 2>&1','verify.out')"
run C8 "$P
sub('$S/README.md','No number in the sweep, no split class','Two sweep counts changed; no split class')"
run C9 "$P
sub('$OI/README.md','and it is *not* a function of the fixed-\`N\` hypergraph','and (per the ledger, not here) not a function of the fixed-N hypergraph')"
