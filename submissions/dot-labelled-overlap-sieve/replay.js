#!/usr/bin/env node
// SCRIPT: replay.js
'use strict';
/*
Erdos #30: labelled wrap-deletion sieve. Run with: node replay.js
N counts integer slots [0,N-1]; a ruler is any nonempty increasing line
Sidon set, normalized to min=0. Both mirrors are retained if distinct.
M runs N through 2N-3 inclusive: max sum of two DISTINCT positive
lengths <=2N-3, and an antipodal length 2d=M still must be tested at
M=2N-2. The historic census intentionally excludes that last modulus.
Events count two directed duplicate pairs related by reversal as one,
with antipodal repeats counted once. Distinct events with identical
support may be deduplicated for covering, not for counting.
*/
const assert=require('node:assert/strict');
const bits=n=>{const a=[];for(;n;n&=n-1)a.push(n&-n);return a;};
const toMarks=(v,a)=>a.filter((_,i)=>v&(1<<i));
function isCyclic(a,M){
 const seen=new Set();
 for(const x of a)for(const y of a)if(x!==y){
   const d=(x-y+M)%M;if(seen.has(d))return false;seen.add(d);
 }return true;
}
function distances(a){
 const d=new Map();
 for(let j=1;j<a.length;j++)for(let i=0;i<j;i++){
   const l=a[j]-a[i];assert(!d.has(l));d.set(l,(1<<i)|(1<<j));
 }
 return d;
}
function events(d,M){
 const e=[];
 for(const [l,s] of d){
   if(2*l===M)e.push(s);
   if(2*l<M&&d.has(M-l))e.push(s|d.get(M-l));
 }
 return e;
}
function label(e,n) {
 const incidence=Array.from({length:n},()=>0);
 e.forEach((s,i)=>{for(const b of bits(s))incidence[31-Math.clz32(b)]|=1<<i;});
 return incidence;
}
function hitCounts(I,remaining){
 let top=0;for(const v of I)top=Math.max(top,bits(v&remaining).length);
 let pair=top;
 for(let i=0;i<I.length;i++)for(let j=i+1;j<I.length;j++)
   pair=Math.max(pair,bits((I[i]|I[j])&remaining).length);
 return [top,pair];
}
function packing(E,full){
 const C=new Set();
 for(let i=0;i<E.length;i++)for(let j=i+1;j<E.length;j++)for(let k=j+1;k<E.length;k++){
   const [x,y,z]=[E[i],E[j],E[k]];
   if((x&y)&&(x&z)&&(y&z)&&!(x&y&z))C.add(x|y|z);
 }
 function run(v,tri,memo){
   if(memo.has(v))return memo.get(v);
   let b=0;
   for(const e of E)if((e&v)===e)b=Math.max(b,1+run(v^e,tri,memo));
   if(tri)for(const e of C)if((e&v)===e)b=Math.max(b,2+run(v^e,tri,memo));
   memo.set(v,b);return b;
 }
 const p=run(full,false,new Map());
 return [p,C.size?run(full,true,new Map()):p];
}
function exact(E,v,memo=new Map()){
 if(memo.has(v))return memo.get(v);
 const e=E.find(x=>(v&x)===x);
 if(!e)return 0;
 let best=32;
 for(const b of bits(e))best=Math.min(best,1+exact(E,v^b,memo));
 memo.set(v,best);return best;
}
function minByDirected(a,M){
 const full=(1<<a.length)-1;let best=a.length;
 for(let del=0;del<=full;del++){
   const n=bits(del).length;
   if(n<best&&isCyclic(toMarks(full^del,a),M))best=n;
 }
 return best;
}
function routes(a,M,ev){
 // T stops on the first valid state. Integer powers by propagation.
 const I=label(ev,a.length), n=a.length, full=(1<<n)-1, all=(1<<ev.length)-1;
 const finish=Array(n+1).fill(0),direct=finish.slice();
 let layer=new Map([[0,1]]);
 for(let depth=0;depth<=n;depth++){
   const next=new Map();
   for(const [del,count] of layer){
     const union=bits(del).reduce((s,b)=>s|I[31-Math.clz32(b)],0);
     if(union===all)finish[depth]+=count;
     else for(const b of bits(full^del))next.set(del|b,(next.get(del|b)||0)+count);
   }
   layer=next;
 }
 function walk(del,depth){
   if(isCyclic(toMarks(full^del,a),M)){direct[depth]++;return;}
   for(const b of bits(full^del))walk(del|b,depth+1);
 }
 walk(0,0);assert.deepEqual(finish,direct);return finish;
}
const totals={rulers:0,cells:0,nonempty:0,better:0,improvedCells:0,oldExact:0,newExact:0,oldExactCells:0,newExactCells:0};
const hold={cases:0,at2:0,at3:0,oneStepPrefix:0,twoStepPrefix:0,prefixBetter:0,prefixWorse:0,pairScores:0};
const misses=[];
for(let N=7;N<=23;N++){
 const stats=Array.from({length:N-2},()=>[0,0,0,0]);
 function visit(a,d){
  totals.rulers++;
  for(let M=N;M<=2*N-3;M++){
   const ev=events(d,M),E=[...new Set(ev)];
   if(!E.length){assert(isCyclic(a,M));continue;}
   totals.nonempty++;
   const n=a.length, full=(1<<n)-1,r=exact(E,full);
   assert.equal(minByDirected(a,M),r);
   const [solo,triple]=packing(E,full), I=label(ev,n), all=(1<<ev.length)-1;
   assert(ev.length<31);
   const [one,two]=hitCounts(I,all),cut=one===ev.length?1:two===ev.length?2:3;
   const mixed=Math.max(triple,cut);
   assert(solo<=triple&&triple<=mixed&&mixed<=r);
   totals.better+=triple>solo;totals.oldExact+=triple===r;totals.newExact+=mixed===r;
   if(triple<r)misses.push({N,M,a,r,triple,mixed});
   [solo,triple,mixed,r].forEach((v,i)=>stats[M-N][i]=Math.max(stats[M-N][i],v));
   if(N>=18&&r>=2){
     hold.cases++;hold.at2+=r===2;hold.at3+=r===3;
     let g=0,pq=0,best=-1;
     for(let i=1;i<n;i++)if(bits(I[i]).length>bits(I[g]).length)g=i;
     for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
       hold.pairScores++;const h=bits(I[i]|I[j]).length;
       if(h>best){best=h;pq=(1<<i)|(1<<j);}
     }
     const x=1+exact(E,full^(1<<g))===r,y=2+exact(E,full^pq)===r;
     hold.oneStepPrefix+=x;hold.twoStepPrefix+=y;hold.prefixBetter+=y&&!x;hold.prefixWorse+=x&&!y;
   }
  }
  for(let x=a.at(-1)+1;x<N;x++){
   const ds=a.map(y=>x-y);
   if(ds.some(l=>d.has(l)))continue;
   const next=new Map(d);
   ds.forEach((l,i)=>next.set(l,(1<<i)|(1<<a.length)));
   visit([...a,x],next);
  }
 }
 visit([0],new Map());
 for(const [p,q,s,r] of stats){
   totals.cells++;totals.improvedCells+=q>p;totals.oldExactCells+=q===r;totals.newExactCells+=s===r;
 }
}
assert.deepEqual(totals,{rulers:16381,cells:221,nonempty:156004,better:5686,improvedCells:45,oldExact:156000,newExact:156004,oldExactCells:219,newExactCells:221});
console.log('CENSUS',JSON.stringify(totals));
console.log('FORMER MISSES',JSON.stringify(misses));
console.log('LARGER-CELL PREFIX COMPARISON',JSON.stringify(hold));
const fixtures=[
 [[0,1,4,9,11],12,2],[[0,1,4,9,11],22,1],
 [[0,1,4,10,15,17],19,3],
 [[0,1,3,8,19,23,29],30,2],[[0,1,3,10,18,23,29],30,3]];
for(const [a,M,rho] of fixtures){
 const e=events(distances(a),M), E=[...new Set(e)], v=(1<<a.length)-1;
 assert.equal(minByDirected(a,M),rho);
 const I=label(e,a.length),left=I.map(x=>e.length-bits(x).length).sort((a,b)=>a-b);
 if(M===30)assert.deepEqual(left,[3,4,4,4,4,5,5]);
 if(M===19){
   assert.equal(E.length,6);
   assert(E.every(x=>bits(x).length===3));
   assert(I.every(x=>bits(x).length===3));
   for(let i=0;i<E.length;i++)assert.equal(exact(E.filter((_,j)=>i!==j),v),2);
 }
 const f=routes(a,M,e);assert.equal(f.findIndex(x=>x>0),rho);
 console.log('FIXTURE',JSON.stringify({a,M,rho,events:e.length,firstPeel:left,routes:f}));
}
// Boundary control: at M=2N-2 a single antipodal pair is still possible;
// at M=2N-1 not even that loss remains. This is outside the historic range.
assert(!isCyclic([0,11],22));
assert(isCyclic([0,11],23));
console.log('PASS: full directed replay; route fixtures; minimal six-event obstruction; antipodal boundary');


// Larger stress test: deterministic random greedy rulers. Not uniform,
// not an independent sample of all rulers. Each shot: seven to ten marks
// in 70 slots, one random wrapping modulus between span+1 and 2*span-1.
let seed=0x30ed2026;
function rng(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n;}
const stress={draws:10000,used:0,r3:0,r4plus:0,missGreedy1:0,missGreedy2:0,pairTrials:0,candidateTriples:0};
let breaker=null;
for(let k=0;k<stress.draws;k++){
 const n=7+rng(4), a=[0], d=new Set();
 while(a.length<n){let choices=[];
   for(let x=1;x<70;x++)if(!a.includes(x)){
    const ds=a.map(y=>Math.abs(x-y));
    if(new Set(ds).size===ds.length&&ds.every(l=>!d.has(l)))choices.push([x,ds]);
   }
   if(!choices.length)break;
   const [x,ds]=choices[rng(choices.length)];a.push(x);for(const l of ds)d.add(l);
 }
 if(a.length<n)continue;
 a.sort((x,y)=>x-y);const span=a.at(-1),M=span+1+rng(span-1),E=events(distances(a),M);
 const full=(1<<n)-1,r=exact(E,full);stress.used++;
 if(r<3)continue;
 if(r===3)stress.r3++;else stress.r4plus++;
 const I=label(E,n),all=(1<<E.length)-1;let g=0,pq=0,best=-1,routePairs=0,triples=0;
 for(let i=1;i<n;i++)if(bits(I[i]).length>bits(I[g]).length)g=i;
 for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
    stress.pairTrials++;const h=bits(I[i]|I[j]).length;
    if(h>best){best=h;pq=(1<<i)|(1<<j);}
    if(I.some((t,v)=>v!==i&&v!==j&&(I[i]|I[j]|t)===all))routePairs++;
    for(let v=j+1;v<n;v++)if((I[i]|I[j]|I[v])===all)triples++;
 }
 stress.candidateTriples+=triples;assert.equal(routePairs>0,r===3);
 const miss1=1+exact(E,full^(1<<g))>r,miss2=2+exact(E,full^pq)>r;
 stress.missGreedy1+=miss1;stress.missGreedy2+=miss2;
 if(miss2&&r===3&&!breaker){assert.equal(minByDirected(a,M),3);breaker={a,M,pair:toMarks(pq,a),best,events:E.length,firstHitRoutes:6*triples};}
}
console.log('LARGER STRESS',JSON.stringify(stress));
console.log('GREEDY-PAIR BREAKER',JSON.stringify(breaker));

