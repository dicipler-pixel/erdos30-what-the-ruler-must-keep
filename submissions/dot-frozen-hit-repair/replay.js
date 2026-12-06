// SCRIPT: STEADY_CORE_FROZEN_HIT_REPLAY
"use strict";
const assert = require("node:assert/strict");
function census() {
function ledger(A) {const k=A.length,T=Array.from({length:A.at(-1)+1},()=>[]); for(let j=1;j<k;j++)for(let i=0;i<j;i++)T[A[j]-A[i]].push([i,j]);return T;}
function moves(A, z=-1){let M=[];for(let i=1;i<A.length-1;i++)if(i!==z)for(let s of [-1,1])if(A[i]+s>A[i-1]&&A[i]+s<A[i+1]){let B=A.slice();B[i]+=s;M.push([i,s,B]);}return M;}
function slowSidon(A){let a=[];for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)a.push(A[j]-A[i]);a.sort((a,b)=>a-b);return a.every((v,i)=>!i||a[i-1]!==v);}
const pop = m=>m.toString(2).replace(/0/g,"").length;
const counts={},groups={},best=[],allBy={};
let six=0;
for(let D=34;D<=40;D++){
 const U=new Uint8Array(D+1);U[D]=1;const data={rulers:0,alreadyValid:0,broken:0,repairable:0,emptyCore:0,nonemptyButNoRepair:0};counts[D]=data;
 function use(A) {
   data.rulers++; if(!slowSidon(A))throw Error();
   for(let [i,s,B] of moves(A)){
    let T=ledger(B),repeat=T.flatMap((p,d)=>p.length>1?[[d,p]]:[]);if(!repeat.length){data.alreadyValid++;continue;}data.broken++;
    let score=0, mask=126 & ~(1<<i);
    for(const [d,P] of repeat)for(let b=1;b<P.length;b++)for(let a=0;a<b;a++){score++;mask &= (1<<P[a][0])|(1<<P[a][1])|(1<<P[b][0])|(1<<P[b][1]);}
    if(!mask)data.emptyCore++;
    const legal=moves(B,i); const W=legal.filter(([j,s,C])=>slowSidon(C));
    if(W.some(([j])=>!(mask&(1<<j))))throw Error("unsafe");
    six+=legal.length;
    if(W.length)data.repairable++; else if(mask)data.nonemptyButNoRepair++;
    let g=groups[D+"|"+score]??=[0,0];g[0]++;g[1]+=!!W.length;
    let K=[D,i,s,B[i],repeat.map(([d,p])=>d+":"+p.length).join(",")].join("|");
    let Q=allBy[K]??=[null,null];
    let R={D,i,s,A,B,score,mask,W,repeat:repeat.map(([d,p])=>[d,p.map(([i,j])=>[B[i],B[j]])])};
    if(!Q[+!!W.length] || (!W.length&&Q[0].mask!==0 && mask===0))Q[+!!W.length]=R;
   }
 }
 function visit(A){
   let n=A.length;if(n===7){use([...A,D]);return;}
   for(let v=A.at(-1)+1;v<=D-(7-n);v++){
    let a=A.map(p=>v-p);a.push(D-v);if(new Set(a).size!==a.length||a.some(x=>U[x]))continue;
    a.forEach(x=>U[x]=1);A.push(v);visit(A);A.pop();a.forEach(x=>U[x]=0);
   }
 }
 visit([0]);
}
for(const q of Object.values(allBy))if(q.every(Boolean))best.push(q);
best.sort((x,y)=>Number(x[0].mask!==0)-Number(y[0].mask!==0)||x[0].D-y[0].D||x[0].score-y[0].score);
return {counts,six,groups,matched:best.length,best:best.slice(0,10)};}
const result = census();
const panels = Object.values(result.counts);
const totals = Object.fromEntries(Object.keys(panels[0]).map(k => [k, panels.reduce((a,r)=>a+r[k],0)]));
assert.deepEqual(panels.map(r=>r.rulers), [2,18,28,96,182,384,758]);
assert.deepEqual(Object.values(totals), [1468,128,15458,602,9218,5638]);
const points = [
  [0,1,8,18,29,32,34,38],
  [0,1,14,22,29,32,34,38]
];
function scan(A) {
 const counts = new Map();
 for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++){
   const d=A[j]-A[i],P=counts.get(d)??[]; P.push([A[i],A[j]]); counts.set(d,P);
 }
 return [...counts].filter(([,P])=>P.length>1).sort((a,b)=>a[0]-b[0]);
}
const witnesses = points.map(A=>{
 assert.deepEqual(scan(A),[]);
 const B=A.slice(); B[6]=33;
 const repeated=scan(B), repairs=[];
 assert.deepEqual(repeated,[[1,[[0,1],[32,33]]],[32,[[0,32],[1,33]]]]);
 for(let i=1;i<6;i++) for(let d of [-1,1]) {
  const C=B.slice(); C[i]+=d;
  if(!C.every((x,j)=>!j||x>C[j-1]))continue;
  const after=scan(C); if(!after.length) repairs.push({from:B[i],to:C[i],marks:C});
 }
 const C=B.slice(); C[1]=2;
 return {before:A,damaged:B,repeated,move_1_to_2_repeats:scan(C),repairs};
});
assert.equal(witnesses[0].repairs.length,0);
assert.deepEqual(witnesses[0].move_1_to_2_repeats.map(([d])=>d),[6,30]);
assert.deepEqual(witnesses[1].repairs,[{from:1,to:2,marks:[0,2,14,22,29,32,33,38]}]);
console.log(JSON.stringify({by_span:result.counts,totals,legal_repair_moves_tested:result.six,witnesses},null,2));
