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

function probeCounts(q,p,G){
 const v=q*q+q+1,O=orbit(v,p),D=[],rows=[];
 const reps=[],hit=new Uint8Array(v);
 for(let d=1;d<v;d++)if(!hit[d]){
  reps.push(d);
  for(let x=d;!hit[x];x=x*p%v)hit[x]=hit[v-x]=1;
 }
 function visit(i,r){
  if(!r){
   const g=gaps(D,v);if(Math.max(...g)>=G)return;
   const mark=new Uint8Array(v);for(const d of D)mark[d]=1;
   const vals=reps.map(d=>D.reduce((n,x)=>n+mark[(x+d)%v],0));
   rows.push(vals);return;
  }
  for(let j=i;j<O.length;j++)if(O[j].length<=r){D.push(...O[j]);visit(j+1,r-O[j].length);D.length-=O[j].length;}
 }
 visit(0,q+1);
 const universal=reps.filter((_,i)=>rows.every(r=>r[i]!==1));
 const top=reps.map((d,i)=>[d,rows.filter(r=>r[i]!==1).length]).sort((a,b)=>b[1]-a[1]).slice(0,10);
 let two=null;
 for(let i=0;i<reps.length&&!two;i++)for(let j=i+1;j<reps.length;j++)if(rows.every(r=>r[i]!==1||r[j]!==1)){two=[reps[i],reps[j]];break;}
 return {q,n:rows.length,nOrbit:reps.length,universal,two,top,rows,reps};
}

function minimize({reps,rows},mx=9){
 const unique=[...new Map(rows.map(r=>{const V=r.map((x,i)=>x===1?-1:i).filter(x=>x>=0);return [V.join(),V]})).values()];
 const n=unique.length,m=reps.length;
 const cover=Array(m).fill(0n);
 for(let j=0;j<n;j++)for(const i of unique[j])cover[i]|=1n<<BigInt(j);
 const U=(1n<<BigInt(n))-1n;
 const order=unique.map((r,j)=>[r.length,j]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);
 const masks=unique.map((_,i)=>1n<<BigInt(i));
 let nodes=0,out=null;
 for(let d=1;d<=mx&&!out;d++){
  const memo=new Map();
  function dfs(un,needed,path){
   nodes++;if(!un){out=path.map(i=>reps[i]).sort((a,b)=>a-b);return true;}
   if(!needed||(memo.get(un)??0)>=needed)return false;
   let chosen=order.find(j=>un&masks[j]);
   for(const i of unique[chosen]){
    const next=(U^cover[i])&un;
    if(dfs(next,needed-1,[...path,i]))return true;
   }
   memo.set(un,needed);
   return false;
  }
  dfs(U,d,[]);
 }
 return {out,n,nodes};
}

function horizon(D,v,G,reach){
 const g=gaps(D,v),M=Math.max(...g);
 if(M>=G)return null;
 const k=g.length,seen=new Uint8Array(v);
 let firstR=null, firstD=null;
 for(let h=1;h<=k-1;h++){
  let stop=false;
  for(let i=0;i<k;i++){
   let d=0;for(let j=0;j<h;j++)d+=g[(i+j)%k];
   if(seen[d]){stop=true;if(firstR===null)firstR=h;}
   seen[d]=1;
  }
  if(stop)break;
 }
 seen.fill(0);
 for(let i=0;i<k;i++){
  let d=0;for(let h=0;h<k-1;h++){
   d+=g[(i+h)%k];
   if(d>reach)break;
   if(seen[d]&&(firstD===null||d<firstD))firstD=d;
   seen[d]=1;
  }
 }
 return {M,firstR,firstD};
}
function smallHorizons(q,p,G){
 const v=q*q+q+1,O=orbit(v,p),D=[],all=[];
 function visit(i,r){
  if(!r){const x=horizon(D,v,G,G*2);if(x)all.push(x);return;}
  for(let j=i;j<O.length;j++)if(O[j].length<=r){D.push(...O[j]);visit(j+1,r-O[j].length);D.length-=O[j].length;}
 }
 visit(0,q+1);
 const histogram={};let rank=0,label=0;
 for(const a of all){histogram[a.firstR]=(histogram[a.firstR]??0)+1;rank=Math.max(rank,a.firstR);label=Math.max(label,a.firstD??Infinity);}
 return {q,n:all.length,rank,label,histogram};
}

const fs=require("node:fs");
function follow(file){
 const data=fs.readFileSync(file,"utf8");
 const rows=data.split("\n").filter(x=>x.startsWith("row ")).map(x=>{
  const [l,r]=x.split(" / ");const [G,...a]=l.slice(4).split(" ").map(Number);
  return {G,a,R:r.split(" ").map(Number)};
 });
 const target=[16839776,572818,2486].join(" ");
 if(!data.split("\n").includes(target)||rows.length!==74)throw Error("census");
 const v=4161, hit=new Uint8Array(v), reps=[];
 for(let x=1;x<v;x++)if(!hit[x]){reps.push(x);for(let y=x;!hit[y];y=y*2%v)hit[y]=hit[v-y]=1;}
 const Q=rows.map(({G,a,R})=>{
  const S=new Set(a), g=gaps(a,v);
  if(a.length!==65||S.size!==65||a.some(x=>!S.has(2*x%v))||Math.max(...g)!==G||G>=185||new Set(g).size!==g.length)throw Error("bad q64 profile");
  const spans=g.concat(g.map((x,i)=>x+g[(i+1)%g.length]));
  const calc=[...new Set(spans.filter((x,i)=>spans.indexOf(x)<i))].sort((a,b)=>a-b);
  if(calc.join()!==R.join())throw Error("bad q64 repeated label");
  return reps.map(d=>a.reduce((n,x)=>n+S.has((x+d)%v),0));
 });
 const cutoff=Math.max(...rows.map(r=>r.R[0]));
 const r2=[...new Set(rows.flatMap(r=>r.R))].sort((a,b)=>a-b);
 const rankTwo=minimize({reps:r2,rows:rows.map(r=>r2.map(x=>r.R.includes(x)?0:1))},8);
 const full=minimize({reps,rows:Q},3);
 if(cutoff!==49||rankTwo.out.length!==8||full.out.join()!=="71,135")throw Error("q64 result");
 const tight=rows.find(r=>r.R[0]===49);
 const oneBreak=rows.find(r=>r.G===161);
 return {q:64,rows:Q.length,cutoff,rankTwo,full,tight,oneBreak};
}
function replay(file,emit){
 for(const [q,p,G,expected] of [[16,2,44,1],[27,3,67,6],[32,2,76,3]]){
  const {rows,reps,...rest}=probeCounts(q,p,G),m=minimize({reps,rows},expected);
  if(m.out.length!==expected)throw Error("minimal supplier count");
  emit(JSON.stringify({scope:"all candidates below floor",...rest,m}));
  emit(JSON.stringify({scope:"span horizon",...smallHorizons(q,p,G)}));
 }
 emit(JSON.stringify({scope:"after checking adjacent gaps",...follow(file)}));
}
replay(process.argv[2],console.log);
