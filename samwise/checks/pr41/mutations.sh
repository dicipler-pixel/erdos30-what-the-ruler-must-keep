#!/bin/sh
# SCRIPT: mutations.sh -- Samwise mutation controls for PR #41 (scratch copies only)
SRC=/workspace/erdos30-pr41/wt41/submissions/openmath-kimi-review-corrections-extended
m() { name=$1; file=$2; from=$3; to=$4
  d=$(mktemp -d); cp -r $SRC/. $d/; rm -rf $d/_build
  python3 - "$d/$file" "$from" "$to" <<'PY'
import sys; p,a,b=sys.argv[1:]; s=open(p).read(); assert s.count(a)==1,(a,s.count(a)); open(p,'w').write(s.replace(a,b))
PY
  (cd $d && sh replay.sh >/dev/null 2>&1); rc=$?; echo "$name exit=$rc $( [ $rc -ne 0 ] && echo FAIL-as-expected || echo STILL-PASSES)"; rm -rf $d; }
m support16      verify_address_census.py "(133, 71)" "(71, 71)"
m goff16         verify_address_census.py "(4, 16, 72, 45," "(4, 16, 72, 72,"
m cap803         verify_corrections.py "Fraction(803, 20)" "Fraction(41)"
m ratio-bad      verify_corrections.py "assert bad == [1, 3, 5, 6, 9, 13]" "assert bad == [1, 3, 5, 6, 9]"
m orbit16        verify_corrections.py "(4, 44)" "(4, 45)"
m fullrun16      verify_corrections.py "(16, GAPS16, 153, 154)" "(16, GAPS16, 154, 155)"
m generic40      verify_corrections.py "best_generic == 40" "best_generic == 41"
m reversecap     verify_corrections.py "assert all(actual <= generic(j)" "assert all(actual >= generic(j)"
m receipt-edit   receipts/corrections.out "at q=25 generic caps max B=40" "at q=25 generic caps max B=39"
