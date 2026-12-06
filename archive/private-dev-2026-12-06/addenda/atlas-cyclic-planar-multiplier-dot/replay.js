"use strict";

function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
const residue=(x,v)=>((x%v)+v)%v;
function orbit(v,p){
 const hit=new Uint8Array(v),out=[];
 for(let x=0;x<v;x++)if(!hit[x]){
  let y=x,h=[];
  while(!hit[y]){hit[y]=1;h.push(y);y=p*y%v;}
  out.push(h);
 }
 return out;
}
function gaps(A,v){
 const a=A.slice().sort((x,y)=>x-y);
 return a.map((x,i)=>(i+1<a.length?a[i+1]:a[0]+v)-x);
}
function allOrbit(q,p){
 const v=q*q+q+1,k=q+1,O=orbit(v,p),bag=[],subs=new Uint8Array(v+1);
 O.sort((a,b)=>b.length-a.length);
 const hist={};for(const t of O)hist[t.length]=(hist[t.length]||0)+1;
 let total=0,distinct=0,perfect=0,G0=v,G1=v,G2=v;
 const noDup=[],matches=[],byMinRepeat=[];
 function leaf(){
  total++;
  const g=gaps(bag,v),G=Math.max(...g);G0=Math.min(G0,G);
  let repeat=v;
  for(const d of g){if(subs[d])repeat=Math.min(repeat,d);subs[d]=1;}
  for(const d of g)subs[d]=0;
  byMinRepeat.push({G,repeat,marks:q===32?bag.slice().sort((a,b)=>a-b):null,g:q===32?g:null});
  if(repeat!==v)return;
  distinct++;G1=Math.min(G1,G);noDup.push(G);
  const D=new Uint8Array(v);
  for(const x of bag)for(const y of bag)if(x!==y){
   const d=residue(x-y,v);if(D[d])return;D[d]=1;
  }
  perfect++;G2=Math.min(G2,G);
  matches.push(bag.slice().sort((a,b)=>a-b));
 }
 function dfs(i,s){
  if(s===0){leaf();return;}
  for(let j=i;j<O.length;j++){
   const a=O[j];if(a.length>s)continue;
   bag.push(...a);dfs(j+1,s-a.length);bag.length-=a.length;
  }
 }
 dfs(0,k);
 let cutoff=0,tight=null,controls=0;
 for(const x of byMinRepeat)if(x.G<G1){
  controls++;if(x.repeat>cutoff){cutoff=x.repeat;tight=x;}
 }
 return {q,p,hist,total,distinct,perfect,G0,G1,G2,cutoff,tight,controls,matches};
}
function q32Direct(){
 const q=32,v=1057,O=orbit(v,2);
 const A=O.filter(x=>x.length===15),B=O.filter(x=>x.length===3);
 let total=0,distinct=0,perfect=0,G0=v,G1=v,G2=v,Gwith22=v,Gwith23=v,rmax=0;
 for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)for(const b of B){
  const a=[...A[i],...A[j],...b],g=gaps(a,v);
  const G=Math.max(...g);
  G0=Math.min(G0,G);total++;
  const repeats=g.filter((x,j)=>g.indexOf(x)<j);
  if(!repeats.some(x=>x<=22))Gwith22=Math.min(Gwith22,G);
  if(!repeats.some(x=>x<=23))Gwith23=Math.min(Gwith23,G);
  if(repeats.length){
   if(G<76)rmax=Math.max(rmax,Math.min(...repeats));
   continue;
  }
  distinct++;G1=Math.min(G1,G);
  const s=new Set();
  for(let u=0;u<a.length;u++)for(let w=u+1;w<a.length;w++){
   const d=Math.abs(a[u]-a[w]);s.add(Math.min(d,v-d));
  }
  if(s.size===v/2-.5){perfect++;G2=Math.min(G2,G);}
 }
 return {total,distinct,perfect,G0,G1,G2,Gwith22,Gwith23,rmax};
}

function factor(n){const p=[];for(let d=2;d*d<=n;d++)if(n%d===0){p.push(d);while(n%d===0)n/=d;}if(n>1)p.push(n);return p;}
function anchor(q,p){
 const v=q*q+q+1,k=q+1;
 const unitBound=factor(v).map(l=>[l,Math.floor((1+Math.sqrt(1+4*(v/l-1)))/2)]);
 if(unitBound.reduce((n,[l,h])=>n+h,0)>=k)throw Error("unit not certified");
 const O=orbit(v,p),i=O.findIndex(a=>a.includes(1)),A=O[i];
 O.splice(i,1);O.sort((a,b)=>b.length-a.length);
 const seen=new Uint8Array((v+1)/2),bag=[],completions=[];
 let visits=0;
 const fold=(x,y)=>{const d=Math.abs(x-y);return Math.min(d,v-d);};
 function insert(B){
  const undo=[];
  for(let i=0;i<B.length;i++){
   for(let j=0;j<bag.length+i;j++){
    const y=j<bag.length?bag[j]:B[j-bag.length],d=fold(B[i],y);
    if(seen[d]){for(const t of undo)seen[t]=0;return null;}
    seen[d]=1;undo.push(d);
   }
  }
  return undo;
 }
 function dfs(from){
  visits++;
  if(bag.length===k){completions.push(bag.slice());return;}
  for(let i=from;i<O.length;i++){
   const B=O[i];if(B.length>k-bag.length)continue;
   const u=insert(B);if(!u)continue;
   bag.push(...B);dfs(i+1);bag.length-=B.length;for(const t of u)seen[t]=0;
  }
 }
 if(!insert(A))throw Error("bad anchor orbit");
 bag.push(...A);dfs(0);
 let G=v,witness,seenD=new Set();
 for(let u=1;u<v;u++)if(gcd(u,v)===1){
  for(const D of completions){
   const a=D.map(x=>x*u%v).sort((a,b)=>a-b), sig=a.join(",");
   if(seenD.has(sig))continue;seenD.add(sig);
   const g=gaps(a,v),cap=Math.max(...g);
   if(cap<G){G=cap;witness={u,a};}
  }
 }
 return {q,p,v,unitBound,visits,completions:completions.length,normalized:seenD.size,G,witness};
}

function thinQ32(){
 const v=1057,O=orbit(v,2),A=O.filter(x=>x.length===15),B=O.filter(x=>x.length===3);
 const cases=new Map();
 for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)for(const b of B){
  const g=gaps([...A[i],...A[j],...b],v),G=Math.max(...g);
  if(G>=76)continue;
  const r=[...new Set(g.filter((x,i)=>g.indexOf(x)<i))].sort((x,y)=>x-y);
  if(!r.length)throw Error("unexcluded wheel");
  cases.set(r.join(),r);
 }
 const P=[...cases.values()].sort((a,b)=>a.length-b.length);
 let pack=[];
 function packing(i,used,C){
  if(C.length>pack.length)pack=C.slice();
  if(P.length-i+C.length<=pack.length)return;
  for(let j=i;j<P.length;j++)if(P[j].every(d=>!used.has(d)))packing(j+1,new Set([...used,...P[j]]),[...C,P[j]]);
 }
 packing(0,new Set(),[]);
 let best=P.flat().filter((a,i,t)=>t.indexOf(a)===i), n=0;
 function rec(active,chosen){
  n++;
  if(!active.length){if(chosen.length<best.length)best=chosen.slice();return;}
  if(chosen.length+1>=best.length)return;
  for(const d of active[0])rec(active.filter(r=>!r.includes(d)),[...chosen,d]);
 }
 rec(P,[]);
 return {profiles:P.length,singletons:P.filter(a=>a.length===1).flat(),checked:n,pack,best:best.sort((a,b)=>a-b)};
}

function centerCheck(D,q,p){
 const v=q*q+q+1,k=q+1;
 for(const z of [0,1,2,7,Math.floor(v/3),v-1]){
  const A=D.map(d=>(d+z)%v), counts=new Uint16Array(v);
  for(const x of A)for(const y of A)counts[residue(p*x-y,v)]++;
  // Modular inverse of k is -q, since qk=v-1.
  const c=residue(-q*A.reduce((s,y)=>s+y,0),v);
  const shift=residue((p-1)*c,v);
  for(let x=0;x<v;x++)if(counts[x]!== (x===shift?k:1))throw Error("Hall transform");
  const E=new Set(A.map(y=>residue(y-c,v)));
  for(const x of E)if(!E.has(p*x%v))throw Error("Hall center");
 }
 return 6;
}

function main(emit){
 const rows=[[16,2],[27,3],[32,2]].map(x=>allOrbit(...x));
 const direct=q32Direct(),a=rows[2];
 for(const n of ["total","distinct","perfect","G0","G1","G2"])if(a[n]!==direct[n])throw Error(n);
 if(direct.Gwith22>=76||direct.Gwith23!==76||direct.rmax!==23)throw Error("cutoff");
 for(const row of rows){
  const {matches,...x}=row;
  emit(JSON.stringify({test:"orbit union census",...x}));
 }
 emit(JSON.stringify({test:"independent q32 census",...direct}));
 const thin=thinQ32();
 if(thin.best.length!==8||thin.pack.length!==8||thin.profiles!==44)throw Error("label cover");
 emit(JSON.stringify({test:"q32 fixed-length probe",...thin}));
 const checked=[[32,2],[64,2],[81,3],[128,2]].map(x=>anchor(...x));
 if(checked.map(x=>x.G).join()!=="76,185,245,464"||checked.map(x=>x.normalized).join()!=="60,144,432,672")throw Error("anchor census");
 for(const row of checked)emit(JSON.stringify({test:"unit anchor exact census",...row}));
 const controls=rows.reduce((n,x)=>n+centerCheck(x.matches[0],x.q,x.p),0)+checked.reduce((n,x)=>n+centerCheck(x.witness.a,x.q,x.p),0);
 emit(JSON.stringify({test:"translated multiplier correlation",controls}));
}
main(console.log);
