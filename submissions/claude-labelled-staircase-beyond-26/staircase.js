// SCRIPT: LABELLED_STAIRCASE_BEYOND_26
// Extends the exact labelled short-gap staircase past L = 26.
// The solver body is copied without change from
// archive/private-dev-2026-12-06/addenda/atlas-labelled-integer-floor-dot/replay.js
// (function solve). Only the outer loop is new: it starts at L = 27 with the
// proved minimum 8 (the minimum is nondecreasing in L) and logs timings.
// Usage: node staircase.js LMAX [LSTART SSTART]   (one JSON line per L;
// restart from LSTART with the proved minimum SSTART at LSTART-1)
"use strict";
const pair=h=>h*(h+1)/2;
function* partitions(s, ceiling=s,p=[]) {
  if(!s){yield p;return;}
  for(let h=Math.min(s,ceiling);h>=1;h--)yield* partitions(s-h,h,[...p,h]);
}
function solve(L,s) {
  const answers=[];
  for(const p of partitions(s)){
    const caps=p.map(pair);
    if(caps.reduce((a,b)=>a+b,0)<L)continue;
    const later=p.map((_,i)=>caps.slice(i+1).reduce((a,b)=>a+b,0));
    const used=new Uint8Array(L+1), runs=[];
    let nodes=0;
    function walk(i,coords,n,count){
      nodes++;
      const r=p[i]-n, end=coords[n];
      let cap=pair(r)+later[i];
      for(let j=0;j<n;j++)cap+=Math.min(r,Math.max(0,L-end+coords[j]));
      if(count+cap<L)return false;
      if(!r){
        if(i+1===p.length)return count===L;
        const nxt=[0];runs[i+1]=nxt;
        return walk(i+1,nxt,0,count);
      }
      for(let x=end+1;x<=end+L;x++){
        const add=[];let ok=true;
        for(let j=n;j>=0;j--){
          const d=x-coords[j];if(d>L)break;
          if(used[d]){ok=false;break;}
          add.push(d);
        }
        if(!ok)continue;
        for(const d of add)used[d]=1;
        coords[n+1]=x;
        if(walk(i,coords,n+1,count+add.length))return true;
        for(const d of add)used[d]=0;
      }
      coords.length=n+1;
      return false;
    }
    runs[0]=[0];
    const ok=walk(0,runs[0],0,0);
    answers.push({p,nodes,ok});
    if(ok){
      const witness=runs.slice(0,p.length).map((a,i)=>a.slice(0,p[i]+1));
      const ds=witness.flatMap(a=>a.flatMap((x,i)=>a.slice(i+1).map(y=>y-x))).filter(d=>d<=L).sort((a,b)=>a-b);
      if(ds.length!==L||ds.some((d,i)=>d!==i+1))throw Error("bad witness");
      return {answers,witness};
    }
  }
  return {answers};
}
const LMAX=+(process.argv[2]||30);
let s=+(process.argv[4]||8);
for(let L=+(process.argv[3]||27);L<=LMAX;L++){
  const t=[];
  for(;;s++){
    const t0=Date.now();
    const z=solve(L,s);
    t.push({s,...z,ms:Date.now()-t0});
    if(z.witness)break;
  }
  console.log(JSON.stringify({L,min:s,runs:t}));
}
