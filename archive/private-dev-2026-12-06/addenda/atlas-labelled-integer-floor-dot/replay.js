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
function run(){
  let s=0;const out=[];
  for(let L=1;L<=26;L++){
    while(pair(s)<L)s++;
    const t=[];
    for(;;s++){
      const z=solve(L,s);t.push({s,...z});if(z.witness)break;
    }
    out.push({L,min:s,runs:t});
  }
  return out;
}

// Independent gap-vector traversal. Only the number of unformed pairs
// limits a prefix; no positional supplier bound is used.
function independent(L,h,need){
  const taken=new Uint8Array(L+1),g=[],scratch=Array.from({length:h},()=>new Int32Array(h));
  let visited=0;
  function rec(i,k){
    visited++;
    if(k+(h*(h+1)-i*(i+1))/2<need)return false;
    if(i===h)return k>=need;
    for(let x=1;x<=L;x++){
      let d=x,used=0,ok=true;
      const added=scratch[i];
      for(let j=i;d<=L;j--){
        if(taken[d]){ok=false;break;}
        taken[d]=1;added[used++]=d;
        if(j===0)break;
        d+=g[j-1];
      }
      if(ok){
        g[i]=x;
        if(rec(i+1,k+used))return true;
      }
      while(used)taken[added[--used]]=0;
    }
    return false;
  }
  return {L,h,need,exists:rec(0,0),visited};
}

// Port of the finite two-scale floor at e263484, plus exact labelled caps.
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

function main(emit){
  const cover=run();
  const decisive=[[19,6,19],[22,7,22],[22,6,21],[18,6,18],[22,8,22]].map(x=>independent(...x));
  if(decisive.some((r,i)=>r.exists!==(i>=3)))throw Error("independent control failed");
  const panel=comparison(cover,32768);
  const q32=panel.gains.find(x=>x.q===32);
  if(cover.map(x=>x.min).join()!=="1,2,2,3,3,3,4,4,4,5,5,5,5,6,6,6,6,6,7,7,7,8,8,8,8,8" ||
     panel.gains.length!==17 || !q32 || q32.prior[0]!==51 || q32.labels[0]!==52)throw Error("regression");
  for(const row of cover)emit(JSON.stringify(row));
  for(const row of decisive)emit(JSON.stringify(row));
  emit(JSON.stringify(panel));
}

main(console.log);
