#!/bin/sh
# Extract embedded data from the four instruments (inputs: ../../../instruments/*.html copies; see INSTRUMENT_SHA256.txt)
set -e
I=/workspace/samwise-erdos-ruler/instruments
node -e "
const fs=require('fs');
const P=JSON.parse(fs.readFileSync('$I/facelab.script0.js','utf8'));
P.map.forEach(o=>fs.writeFileSync('/tmp/facelab_reach_'+o.k+'.json',JSON.stringify(o.reach)));
fs.writeFileSync('/tmp/facelab_k8_reach.json',JSON.stringify(P.map[0].reach));
global.window={};eval(fs.readFileSync('$I/hotel.script2.js','utf8'));
fs.writeFileSync('/tmp/singer_data.json',JSON.stringify(window.SINGER_DATA));"
