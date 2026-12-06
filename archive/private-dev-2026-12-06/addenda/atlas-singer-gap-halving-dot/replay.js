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

function solveD(L,s,{double=false, cap=Infinity, wide=false}={}) {
  const attempts=[];
  let nodes=0, exhausted=false;
  for(const p of partitions(s)){
    const suffix=p.map((_,i)=>p.slice(i+1).reduce((a,h)=>a+pair(h),0));
    if(pair(p[0])+suffix[0]<L)continue;
    const run=new Int16Array(L+1).fill(-1), off=new Int16Array(L+1);
    const usedAll=new Uint8Array(s*L+1);
    const coef=new Int16Array(p.length*p.length), rays=[];
    const before=nodes, fills=Array.from({length:p.length},(_,i)=>Array.from({length:p[i]+1},()=>new Uint16Array(p[i])));
    function search(i,r,a,k){
      if(++nodes>cap){exhausted=true;return false;}
      const n=p[i]-r, end=a[n];
      let bound=pair(r)+suffix[i];
      for(let j=0;j<n;j++)bound+=Math.min(r,Math.max(0,L-end+a[j]));
      if(k+bound<L)return false;
      if(!r){
        if(i+1===p.length)return k===L;
        rays[i+1]=[0];return search(i+1,p[i+1],rays[i+1],k);
      }
      const add=fills[i][n];
      for(let g=1;g<=L;g++){
        const x=end+g;let z=0,inc=0,ok=true;
        for(let j=n;j>=0;j--){
          const d=x-a[j];
          if(d>L&&!wide)break;
          if(usedAll[d]){ok=false;break;}
          usedAll[d]=1; add[z++]=d;
          if(d<=L){run[d]=i; off[d]=a[j]; inc++;}
        }
        if(ok&&double){
          coef.fill(-32768);
          for(let d=1;d*2<=L;d++)if(run[d]>=0&&run[d*2]>=0){
            const j=run[d]*p.length+run[d*2],dlt=2*off[d]-off[d*2];
            if(coef[j]!==-32768&&coef[j]!==dlt){ok=false;break;}
            coef[j]=dlt;
          }
        }
        if(ok){a[n+1]=x;if(search(i,r-1,a,k+inc))return true;}
        while(z){const d=add[--z];usedAll[d]=0;if(d<=L)run[d]=-1;}
        if(exhausted)return false;
      }
      return false;
    }
    rays[0]=[0];const ok=search(0,p[0],rays[0],0);
    attempts.push({p,nodes:nodes-before,ok});
    if(exhausted)return {L,s,attempts,exhausted};
    if(ok){
      const witness=rays.map((a,i)=>a.slice(0,p[i]+1));
      const ds=witness.flatMap(a=>a.flatMap((x,i)=>a.slice(i+1).map(y=>y-x))).filter(d=>d<=L).sort((a,b)=>a-b);
      if(ds.length!==L||ds.some((d,i)=>d!==i+1))throw Error("witness labels");
      return {L,s,attempts,witness};
    }
  }
  return {L,s,attempts};
}

function solveWeak(L,s,{double=false, cap=Infinity, wide=false}={}) {
  const attempts=[];
  let nodes=0, exhausted=false;
  for(const p of partitions(s)){
    const suffix=p.map((_,i)=>p.slice(i+1).reduce((a,h)=>a+pair(h),0));
    if(pair(p[0])+suffix[0]<L)continue;
    const run=new Int16Array(L+1).fill(-1), off=new Int16Array(L+1);
    const usedAll=new Uint8Array(s*L+1);
    const coef=new Int16Array(p.length*p.length), rays=[];
    const before=nodes, fills=Array.from({length:p.length},(_,i)=>Array.from({length:p[i]+1},()=>new Uint16Array(p[i])));
    function search(i,r,a,k){
      if(++nodes>cap){exhausted=true;return false;}
      const n=p[i]-r, end=a[n];
      let bound=pair(r)+suffix[i];
      bound+=n*r;
      if(k+bound<L)return false;
      if(!r){
        if(i+1===p.length)return k===L;
        rays[i+1]=[0];return search(i+1,p[i+1],rays[i+1],k);
      }
      const add=fills[i][n];
      for(let g=1;g<=L;g++){
        const x=end+g;let z=0,inc=0,ok=true;
        for(let j=n;j>=0;j--){
          const d=x-a[j];
          if(d>L&&!wide)break;
          if(usedAll[d]){ok=false;break;}
          usedAll[d]=1; add[z++]=d;
          if(d<=L){run[d]=i; off[d]=a[j]; inc++;}
        }
        if(ok&&double){
          coef.fill(-32768);
          for(let d=1;d*2<=L;d++)if(run[d]>=0&&run[d*2]>=0){
            const j=run[d]*p.length+run[d*2],dlt=2*off[d]-off[d*2];
            if(coef[j]!==-32768&&coef[j]!==dlt){ok=false;break;}
            coef[j]=dlt;
          }
        }
        if(ok){a[n+1]=x;if(search(i,r-1,a,k+inc))return true;}
        while(z){const d=add[--z];usedAll[d]=0;if(d<=L)run[d]=-1;}
        if(exhausted)return false;
      }
      return false;
    }
    rays[0]=[0];const ok=search(0,p[0],rays[0],0);
    attempts.push({p,nodes:nodes-before,ok});
    if(exhausted)return {L,s,attempts,exhausted};
    if(ok){
      const witness=rays.map((a,i)=>a.slice(0,p[i]+1));
      const ds=witness.flatMap(a=>a.flatMap((x,i)=>a.slice(i+1).map(y=>y-x))).filter(d=>d<=L).sort((a,b)=>a-b);
      if(ds.length!==L||ds.some((d,i)=>d!==i+1))throw Error("witness labels");
      return {L,s,attempts,witness};
    }
  }
  return {L,s,attempts};
}
function halvingMax(k,G) {
 const best=new Float64Array(k+1).fill(-Infinity);best[0]=0;
 for(let odd=1;odd<=G;odd+=2){
  const tail=[0];for(let g=odd;g<=G;g*=2)tail.push(tail.at(-1)+g);
  for(let j=k;j>=1;j--)for(let n=1;n<tail.length&&n<=j;n++)best[j]=Math.max(best[j],best[j-n]+tail[n]);
 }
 return best[k];
}
function halvingFloor(q){
 const v=q*q+q+1,k=q+1;
 let a=k,b=2*k-1;
 while(a<b){const g=Math.floor((a+b)/2);if(halvingMax(k,g)<v)a=g+1;else b=g;}
 return {q,G:a,before:halvingMax(k,a-1),at:halvingMax(k,a)};
}

function dual(k,G){
  // Score 5*g - 2*G. Each chain prefix has increasing increments,
  // so its max score is achieved by the full chain or no gaps.
  let upper=2*G*k;
  for(let odd=1;odd<=G;odd+=2){
    let t=0;for(let g=odd;g<=G;g*=2)t+=5*g-2*G;
    upper+=Math.max(0,t);
  }
  return upper;
}
function dualFloor(q){
  // The slope 2G/5 depends on G, so avoid assuming monotonicity of this
  // particular dual score. An exclusion at G automatically excludes all smaller caps.
  const v=q*q+q+1,k=q+1;
  let best=0,score=0;
  for(let g=Math.floor(1.6*q)+5;g>=k-1;g--){
    if(dual(k,g)<5*v){best=g+1;score=dual(k,g);break;}
  }
  return {q,G:best,score5:score,goal5:5*v};
}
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

function crossFloor(q){
 const k=q+1,v=q*q+q+1,A=priorCaps(3*isqrt(q)+10),cut=[0,1,2,4,5,8,10,12,16,29];
 let sum=0,max=0,prefix=0,count=0;
 for(let j=1;j<A.length&&j<k;j++){
  sum+=Math.min(A[j],cut[j]??Infinity);
  const b=k-j, f=Math.floor((v-sum+C2(b)+b-1)/b);
  if(f>max){max=f;prefix=sum;count=j;}
 }
 return {q,max,prefix,count};
}

function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
function rawControls(data){
 const rows=[];
 for(const [q0,{v,D,least_G}] of Object.entries(data)){
  const q=Number(q0);if((q&(q-1))!==0)continue;
  const set=new Set(D),diff=new Uint8Array(v);
  if(D.length!==q+1||v!==q*q+q+1||D.some(x=>!set.has(2*x%v)))throw Error("normalization");
  for(const a of D)for(const b of D)if(a!==b&&diff[(a-b+v)%v]++)throw Error("duplicate difference");
  const got=new Uint8Array(v);let n=0,min=v,nEven=0,cutChecks=0;
  for(let u=1;u<v;u++){
   if(got[u]||gcd(u,v)!==1)continue;
   for(let x=u;!got[x];x=2*x%v)got[x]=got[v-x]=1;
   const a=D.map(x=>x*u%v).sort((a,b)=>a-b);
   const g=a.map((x,i)=>i+1<a.length?a[i+1]-x:v+a[0]-x);
   const S=new Set(g);if(S.size!==g.length)throw Error("duplicate gap");
   for(const d of g)if(d%2===0){nEven++;if(!S.has(d/2))throw Error("half gap missing");}
   for(const [L,k] of [[5,4],[8,5],[10,6],[12,7],[16,8],[29,9]]){
    cutChecks++;if(g.filter(x=>x<=L).length<k)throw Error("cut fails");
   }
   n++;min=Math.min(min,Math.max(...g));
  }
  if(min!==least_G)throw Error("census mismatch "+[q,min,least_G]);
  rows.push({q,classes:n,min,nEven,cutChecks});
 }
 return rows;
}
function bruteControls(){
 let checks=0;
 for(let G=1;G<=13;G++){
  const best=new Float64Array(G+1).fill(-Infinity);
  for(let m=0;m<(1<<G);m++){
   let k=0,t=0,ok=true;
   for(let x=1;x<=G;x++)if(m&(1<<(x-1))){
    if(x%2===0&&!(m&(1<<(x/2-1)))){ok=false;break;}
    k++;t+=x;
   }
   if(ok)best[k]=Math.max(best[k],t);
  }
  for(let k=0;k<=G;k++){
   if(halvingMax(k,G)!==best[k]||dual(k,G)<5*best[k])throw Error("max/dual mismatch");
   checks++;
  }
 }
 return checks;
}

function main(data,emit){
 const tests=[[5,3],[8,4],[10,5],[12,6],[16,7]];
 for(const [L,s] of tests){
  const a=solveD(L,s,{double:true}),b=solveWeak(L,s,{double:true});
  if(a.witness||b.witness||a.exhausted||b.exhausted)throw Error("doubling cutoff");
  emit(JSON.stringify({test:"doubling cutoff",a,b}));
 }
 for(const wide of [false,true]){
  const eight=solveD(29,8,{wide}),nine=solveD(29,9,{wide});
  if(eight.witness||!nine.witness)throw Error("ordinary cutoff");
  emit(JSON.stringify({test:"ordinary cutoff",wide,eight,nine}));
 }
 const panel=Array.from({length:15},(_,i)=>dualFloor(2**(i+1)));
 if(panel[5].G!==103||panel[6].G!==205||panel[14].G!==52434)throw Error("dual regression");
 const dp=panel.slice(0,10).map(({q,G})=>{const z=halvingFloor(q);if(z.G!==G)throw Error("DP mismatch");return z;});
 const cross=[64,128].map(crossFloor);
 if(cross[0].max!==101||cross[1].max!==198)throw Error("rank regression");
 emit(JSON.stringify({test:"circumference certificates",panel,dp,cross}));
 emit(JSON.stringify({test:"brute-force closure controls",checks:bruteControls()}));
 for(const row of rawControls(data))emit(JSON.stringify({test:"raw mark checks",...row}));
}

const input=require("node:fs").readFileSync(require("node:path").join(__dirname,"../atlas-two-scale-dot/singer_sets.json"),"utf8");
main(JSON.parse(input),console.log);
