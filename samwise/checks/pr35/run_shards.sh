#!/bin/sh
# SCRIPT: run_shards.sh  (samwise) usage: run_shards.sh P L h1 [h2..] ; shards by first gap 1..L
P=$1; shift; L=$1; shift; S="$*"; tag=$(echo "$L-$S" | tr ' ' '_')
seq 1 $L | xargs -P $P -I{} sh -c "./sw_cover $L $S -f {} > shards/$tag-f{}.txt"
cat $(seq -f "shards/$tag-f%g.txt" 1 $L) > $tag.out
awk -v t=$tag '{split($4,a,"=");split($5,b,"=");e+=a[2];n+=b[2]} END{print t, "shards",NR,"exists",e,"nodes",n}' $tag.out
