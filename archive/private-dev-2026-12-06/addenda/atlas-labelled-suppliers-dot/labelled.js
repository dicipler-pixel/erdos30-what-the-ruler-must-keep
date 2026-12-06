
const G=[0,0,1,3,6,11,17,25,34,44,55,72,85,106,127,151,177];
function exact(t,L,budget=10000000){
 const x=[0];let best=-1,w=null,nodes=0,cut=false;
 const H=G.reduce((m,v,k)=>v<=L?k-1:m,0);
 function go(n,edges){
   if(++nodes>budget){cut=true;return;}
   if(n===t+1){if(edges>best){best=edges;w=x.slice(0,n);}return}
   let ub=edges;for(let j=n;j<=t;j++)ub+=Math.min(j,H);
   if(ub<=best)return;
   let lo=x[n-1]+1;
   for(let i=0;i<n;i++)lo=Math.max(lo,x[i]+G[n-i+1]);
   for(let y=lo;y<=x[n-1]+L&&!cut;y++){
     let e=0;for(let i=n-1;i>=0 && y-x[i]<=L;i--)e++;
     x[n]=y;go(n+1,edges+e);
   }
 }
 go(1,0);
 return {L,t,best,exact:!cut,nodes,w};
}

function cover(L){
 const pow=1<<L,U=pow-1, bestRun=new Uint8Array(pow);bestRun.fill(255);
 const example=Array(pow), memo=new Map(), path=[];
 function gen(suffix,mask){
  const k=mask*pow+suffix, depth=path.length;
  if(memo.has(k)&&memo.get(k)<=depth)return;
  memo.set(k,depth);
  if(mask&&depth<bestRun[mask]){bestRun[mask]=depth;example[mask]=path.slice()}
  for(let g=1;g<=L;g++){
   const next=((suffix<<g)|(1<<(g-1)))&U;
   if(!(next&mask)){path.push(g);gen(next,mask|next);path.pop()}
  }
 }
 gen(0,0);
 const dp=new Uint8Array(pow);dp.fill(255);dp[0]=0;
 const chosen=new Int32Array(pow);
 for(let m=1;m<=U;m++){
  const bit=m&-m;
  for(let s=m;s;s=(s-1)&m)if((s&bit)&&bestRun[s]!==255){
   const cost=dp[m^s]+bestRun[s];
   if(cost<dp[m]){dp[m]=cost;chosen[m]=s;}
  }
 }
 const runs=[];for(let m=U;m;){const a=chosen[m];runs.push(example[a]);m^=a}
 const d=[];
 for(const r of runs)for(let i=0;i<r.length;i++){let x=0;for(let j=i;j<r.length;j++){x+=r[j];if(x<=L)d.push(x);else break}}
 d.sort((a,b)=>a-b);
 if(d.length!==L||d.some((v,i)=>v!==i+1))throw Error('invalid cover');
 return {L,minShort:dp[U],runs,states:memo.size};
}

const maxima=[[6,5],[6,8],[11,6],[11,7],[12,7],[12,8],[14,8],[16,8],[16,9]].map(([L,t])=>exact(t,L));
for(const x of maxima)console.log(JSON.stringify(x));
for(let L=1;L<=16;L++){
 const b=cover(L),C=[0],opts=[0]; let plain=0;
 for(let n=1;n<=b.minShort;n++){
  const z=exact(n,L);if(!z.exact)throw Error("unexpected cutoff on comparison");
  opts[n]=z.best;C[n]=0;for(let t=1;t<=n;t++)C[n]=Math.max(C[n],C[n-t]+opts[t]);
  if(C[n]>=L){plain=n;break}
 }
 if(!plain)throw Error("unlabelled witness missing");
 console.log(JSON.stringify({...b,spanOnlyMin:plain,finite:true}));
}
let n=0,ok=0;
for(let a=1;a<=14;a++)for(let b=1;b<=14;b++)for(let c=1;c<=14;c++)for(let d=1;d<=14;d++)for(let e=1;e<=14;e++){
 n++;const g=[a,b,c,d,e],ct=new Uint8Array(15);
 for(let i=0;i<5;i++){let u=0;for(let j=i;j<5;j++){u+=g[j];if(u>14)break;ct[u]++}}
 if(ct.slice(1).every(v=>v===1))ok++;
}
console.log(JSON.stringify({L:14,oneRunVectors:n,covering:ok}));
if(n!==537824||ok!==0)throw Error("unexpected cover");
