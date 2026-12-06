#!/bin/sh
# derives opt[j] progressively (min span found by the census itself), then censuses k=8..12 up to the Face Lab band tops
set -e
opts="1"
for k in 3 4 5 6 7; do
  D=$(( k*(k-1)/2 * 2 ));   # generous cap; Golomb length <= k^2
  first=$(/tmp/gcen $k $((k*k)) $opts 2>/dev/null | head -1 | awk '{print $2}')
  echo "opt[$k]=$first"; opts="$opts $first"
done
echo "$opts" > /tmp/opts_upto7
