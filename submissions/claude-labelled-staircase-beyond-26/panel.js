// SCRIPT: STAIRCASE_PANEL_COMPARISON
// Prime-power gap-floor panel (q <= 32768) with the labelled caps through L = 26 (archive receipt)
// versus caps through the new receipt. hbound, twice, priorCaps and comparison are copied unchanged
// from archive/private-dev-2026-12-06/addenda/atlas-labelled-integer-floor-dot/replay.js lines 96-150.
// Usage: node panel.js   (reads ../../archive/.../receipt.out and ./receipt.jsonl)
"use strict";
const fs=require("fs");
const C2=a=>a*(a-1)/2;
const isqrt=n=>Math.floor(Math.sqrt(n));
function hbound(L){
  let n=Math.floor((1+isqrt(1+8*L))/2);
  for(let t=1;t<Math.min(n,2*isqrt(isqrt(L))+4);t++){
    const m=Math.floor((isqrt(1+4*L*t*(t+1))-1)/2);
    n=Math.min(n,Math.max(t,Math.floor((m+t*(t+1)/2)/t)));
  }
  return n-1;
}
function twice(t,H,K){
  if(t<=H)return t*(t+1);
  if(t<=K)return 2*H*t-H*(H-1);
  const d=K-H;
  return (t+1)*K-d*(d+1);
}
function priorCaps(M){
  const A=[0];
  let j=1;
  for(let L=1;L<=1+C2(M)&&j<=M;L++){
    const H=hbound(L),K=Math.min(2*H,Math.max(H,hbound(2*L)));
    while(j<=M){
      const s=j-1,f=Math.min(s,K);
      if(s&&(s*twice(f,H,K)>=2*L*f||twice(s,H,K)>=2*L))break;
      A[j++]=L;
    }
  }
  for(let i=1;i<=M;i++)A[i]=Math.min(A[i]??Infinity,1+C2(i));
  return A;
}
function comparison(out,Q){
  const A=priorCaps(3*isqrt(Q)+10), B=A.slice();
  for(const {L,min} of out)for(let j=1;j<=min;j++) B[j]=Math.min(B[j],L);
  const powers=new Set();
  for(let p=2;p<=Q;p++){
    let prime=true;
    for(let d=2;d*d<=p;d++)if(!(p%d)){prime=false;break;}
    if(prime)for(let q=p;q<=Q;q*=p)powers.add(q);
  }
  const rows=[...powers].sort((a,b)=>a-b).map(q=>{
    const v=q*q+q+1,k=q+1,M=Math.min(k-1,3*isqrt(q)+10);
    const floor=C=>{
      let sum=0,max=0,arg=0;
      for(let j=1;j<=M;j++){
        sum+=C[j];
        const b=k-j,f=Math.floor((v-sum+C2(b)+b-1)/b);
        if(f>=max){max=f;arg=j;}
      }
      return [max,arg];
    };
    return {q,prior:floor(A),labels:floor(B)};
  });
  return {prefixPrior:A.slice(1,9),prefixNew:B.slice(1,9),total:rows.length,gains:rows.filter(x=>x.prior[0]<x.labels[0]),powers2:rows.filter(x=>(x.q&(x.q-1))===0)};
}
const old=fs.readFileSync(__dirname+"/../../archive/private-dev-2026-12-06/addenda/atlas-labelled-integer-floor-dot/receipt.out","utf8").trim().split("\n").map(JSON.parse).filter(r=>r.min!==undefined);
const add=fs.readFileSync(__dirname+"/receipt.jsonl","utf8").trim().split("\n").map(JSON.parse);
if(old.length!==26)throw Error("archive receipt changed");
const A=comparison(old,32768), B=comparison(old.concat(add),32768);
const key=r=>r.q, a=new Map(), b=new Map();
// rebuild full rows for both (comparison only returns gains vs prior); recompute directly
function rows(cover){const P=comparison(cover,32768);return P;}
console.log(JSON.stringify({caps_through:26,gains_vs_two_scale:A.gains.length}));
console.log(JSON.stringify({caps_through:old.concat(add).at(-1).L,gains_vs_two_scale:B.gains.length}));
const oldMap=new Map(A.gains.map(g=>[g.q,g.labels[0]]));
const extra=B.gains.filter(g=>(oldMap.get(g.q)??g.prior[0])<g.labels[0]).map(g=>({q:g.q,two_scale:g.prior,caps26:oldMap.get(g.q)??g.prior[0],capsNew:g.labels}));
console.log(JSON.stringify({extra_raised_by_new_caps:extra.length,rows:extra}));
console.log(JSON.stringify({powers2_new:B.powers2.map(x=>[x.q,x.labels[0],x.labels[1]])}));
