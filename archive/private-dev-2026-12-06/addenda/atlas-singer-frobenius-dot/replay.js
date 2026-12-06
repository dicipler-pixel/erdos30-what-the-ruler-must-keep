"use strict";

function gcd(x,y){while(y)[x,y]=[y,x%y];return x;}
function direct(p,q,G,a,b){
 let z=a*G*(q+1);
 for(let r=1;r<=G;r++)if(r%p){
  let w=0;for(let x=r;x<=G;x*=p)w+=b*x-a*G;
  z+=Math.max(0,w);
 }
 return z;
}
function score(p,q,G,a,b){
 let z=a*G*(q+1),pw=1,R=1;
 for(let m=1;pw<=G;m++){
  const l=Math.max(Math.floor(G/(p*pw))+1,Math.floor(a*G*m/(b*R))+1),h=Math.floor(G/pw);
  if(l<=h){
   const f=Math.ceil(l/p),g=Math.floor(h/p),n=h-l+1;
   const count=n-Math.max(0,g-f+1);
   const sum=(l+h)*n/2-(f<=g?p*(f+g)*(g-f+1)/2:0);
   z+=b*R*sum-a*G*m*count;
  }
  pw*=p;R=p*R+1;
 }
 return z;
}
function frac(a,b=1n){
 const d=gcd(a<0n?-a:a,b);return [a/d,b/d];
}
const add=([a,b],[c,d])=>frac(a*d+b*c,b*d);
const sub=([a,b],[c,d])=>frac(a*d-b*c,b*d);
const mul=([a,b],[c,d])=>frac(a*c,b*d);
function coefficient(p0,a0,b0){
 const [p,a,b]=[p0,a0,b0].map(BigInt);
 let C=[0n,1n],pw=1n,R=1n;
 for(let m=1n;m*a*(p-1n)<p*b;m++){
  const hi=[1n,pw],base=[1n,p*pw],root=frac(a*m,b*R);
  const lo=base[0]*root[1]>base[1]*root[0]?base:root;
  if(lo[0]*hi[1]<hi[0]*lo[1]){
   const H=sub(hi,lo);
   C=add(C,mul(frac((p-1n)*R,2n*p),mul(H,sub(add(hi,lo),mul([2n,1n],root)))));
  }
  pw*=p;R=R*p+1n;
 }
 const t=Number(a)/Number(b),c=2/(t+Math.sqrt(t*t+4*Number(C[0])/Number(C[1])));
 return {p:p0,t:a0+"/"+b0,C:C.join("/"),c};
}
function maxPrefix(p,k,G){
 const d=new Float64Array(k+1).fill(-Infinity);d[0]=0;
 for(let r=1;r<=G;r++)if(r%p){
  const P=[0];for(let x=r;x<=G;x*=p)P.push(P.at(-1)+x);
  for(let j=k;j>=1;j--)for(let n=1;n<P.length&&n<=j;n++)d[j]=Math.max(d[j],d[j-n]+P[n]);
 }
 return d[k];
}
function calc(){
 const cs=[[2,11,27],[3,47,120],[5,11,30],[7,5,14]];
 const certs=[[2,32768,52457],[2,16384,26228],[3,81,129],[3,243,386],[3,729,1157],[3,19683,31227],[5,625,977],[5,3125,4881],[7,343,531],[7,2401,3714]];
 const rows=certs.map(([p,q,floor])=>{
  const [,a,b]=cs.find(z=>z[0]===p),v=q*q+q+1,G=floor-1;
  const bound=score(p,q,G,a,b);
  if(bound!==direct(p,q,G,a,b)||bound>=b*v)throw Error("bad score");
  const dp=q<=729? [maxPrefix(p,q+1,G),maxPrefix(p,q+1,floor)]:null;
  if(dp&&(dp[0]>=v||dp[1]<v))throw Error("DP crossover");
  return {p,q,floor,bound,required:b*v,dp};
 });
 let checks=0;
 for(const [p,a,b] of cs)for(let q=2;q<=16;q++)for(let G=1;G<=160;G++){
  if(score(p,q,G,a,b)!==direct(p,q,G,a,b))throw Error("score route mismatch");
  checks++;
 }
 return {coefficients:cs.map(x=>coefficient(...x)),checks,rows};
}

function scanOrder(g,p,h){
 const pos=new Map(g.map((x,i)=>[x,i])),k=g.length;
 const fails=[];let tests=0;
 for(let i=0;i<k;i++){
  const retain=[0];let span=0;
  for(let j=0;j<h;j++){
   span+=g[(i+j)%k];if(span%p===0)retain.push(span/p);
  }
  if(span%p)continue;
  const target=retain.slice(1).map((x,j)=>x-retain[j]);
  const at=pos.get(target[0]);
  tests++;
  if(at===undefined || target.some((x,j)=>x!==g[(at+j)%k]))
   fails.push({start:i,input:Array.from({length:h},(_,j)=>g[(i+j)%k]),target});
 }
 return {fails,tests};
}
function thirdBreaker(g,p){
 const h=g.slice();let checked=0,passTwo=0,first=null;
 function perm(i){
  if(i===h.length){
   checked++;
   if(scanOrder(h,p,2).fails.length)return;
   passTwo++;
   const x=scanOrder(h,p,3).fails;
   if(x.length&&!first)first={ordered:h.slice(),two:scanOrder(h,p,2),three:x[0]};
   return;
  }
  for(let j=i;j<h.length;j++){
   [h[i],h[j]]=[h[j],h[i]];perm(i+1);[h[i],h[j]]=[h[j],h[i]];
  }
 }
 perm(1);return {checked,passTwo,first};
}

function field(p,n){
 const Q=p**n, phi=Q-1;
 const place=Array.from({length:n},(_,i)=>p**i);
 function digs(x){return place.map(s=>Math.floor(x/s)%p);}
 function times(a,b,lo){
  const x=digs(a),y=digs(b),t=new Int32Array(2*n-1);
  for(let i=0;i<n;i++)if(x[i])for(let j=0;j<n;j++)if(y[j])t[i+j]+=x[i]*y[j];
  for(let i=t.length-1;i>=n;i--){
   const c=(t[i]%p+p)%p;
   if(c)for(let j=0;j<n;j++)t[i-n+j]-=c*lo[j];
  }
  return place.reduce((u,s,i)=>u+((t[i]%p+p)%p)*s,0);
 }
 function pow(a,k,lo){
  let z=1;while(k){if(k%2)z=times(a,z,lo);k=Math.floor(k/2);if(k)a=times(a,a,lo);}return z;
 }
 const primes=[];let h=phi;
 for(let d=2;d*d<=h;d++)if(!(h%d)){primes.push(d);while(!(h%d))h/=d;}
 if(h>1)primes.push(h);
 let poly=0;
 for(let code=1;code<Q;code++)if(code%p){
  const lo=digs(code);
  if(pow(p,phi,lo)===1&&primes.every(d=>pow(p,phi/d,lo)!==1)){poly=code;break;}
 }
 if(!poly)throw Error("no primitive polynomial");
 const lo=digs(poly);
 return {
  poly:[...lo,1],power:(x,k)=>pow(x,k,lo),
  advance(x){
   const t=digs(x),hi=t[n-1];
   return place.reduce((u,s,i)=>u+(((t[i-1]??0)-hi*lo[i]+p*p)%p)*s,0);
  },
  trace0(a,b,c){return place.every(s=>(Math.floor(a/s)%p+Math.floor(b/s)%p+Math.floor(c/s)%p)%p===0);}
 };
}
function raw(p,e){
 const q=p**e,v=q*q+q+1,F=field(p,3*e);
 const D=[];let x=1;
 for(let i=0;i<v;i++){
  if(F.trace0(x,F.power(x,q),F.power(x,q*q)))D.push(i);
  x=F.advance(x);
 }
 const S=new Set(D),diff=new Uint8Array(v);
 if(D.length!==q+1||D.some(x=>!S.has(p*x%v)))throw Error("bad trace set");
 for(const a of D)for(const b of D)if(a!==b&&diff[(a-b+v)%v]++)throw Error("duplicate directed difference");
 const seen=new Uint8Array(v);let classes=0;const totals=[0,0,0,0];
 let hitsFixture=false;
 for(let u=1;u<v;u++){
  if(seen[u]||gcd(u,v)!==1)continue;
  for(let z=u;!seen[z];z=p*z%v)seen[z]=seen[v-z]=1;
  const a=D.map(x=>x*u%v).sort((a,b)=>a-b);
  const g=a.map((x,i)=>i+1<a.length?a[i+1]-x:v+a[0]-x);
  if(q===9&&a.join()==="0,7,19,21,57,58,63,67,80,83")hitsFixture=true;
  for(let h=1;h<=totals.length;h++){
   const {tests,fails}=scanOrder(g,p,h);
   if(fails.length)throw Error("raw order violation");
   totals[h-1]+=tests;
  }
  classes++;
 }
 return {p,e,q,v,poly:F.poly,classes,totals,hitsFixture};
}

function orderedCap9(G){
 const p=3,q=9,k=10,v=91;

 const inv=[];
 for(let m=0;m<(1<<G);m++){
  let w=[],sum=0,ok=true;
  for(let x=1;x<=G;x++)if(m&(1<<(x-1))){
   if(x%p===0&&!(m&(1<<(x/p-1)))){ok=false;break;}
   w.push(x);sum+=x;
  }
  if(ok&&w.length===k&&sum===v)inv.push(w);
 }
 const r={G,inventories:inv.length, tested:0,bestChecks:0,witness:null};
 for(const w of inv){
  const h=w.slice();
  function perm(i){
   if(i===h.length){
    if(h[1]>h[h.length-1])return false;
    r.tested++;
    let a=2;for(;a<k;a++)if(scanOrder(h,p,a).fails.length)break;
    if(a>r.bestChecks){r.bestChecks=a;r.witness=h.slice();}
    return a===k;
   }
   for(let j=i;j<h.length;j++){
    [h[i],h[j]]=[h[j],h[i]];
    if(perm(i+1))return true;
    [h[i],h[j]]=[h[j],h[i]];
   }
   return false;
  }
  if(perm(1))break;
 }
 return r;
}

function addressQ9(){
 const v=91,p=3,k=10,seen=new Uint8Array(v),O=[];
 for(let x=0;x<v;x++)if(!seen[x]){
  let y=x,orb=[];
  while(!seen[y]){seen[y]=1;orb.push(y);y=p*y%v;}
  O.push(orb);
 }
 const picked=[], hist={};for(const o of O)hist[o.length]=(hist[o.length]??0)+1;
 let inventory=0,distinct=0,planar=0,min=v,nonPlanarMin=v,witness;
 function visit(i,n){
  if(n===k){
   inventory++;
   const a=picked.flat().sort((a,b)=>a-b);
   const g=a.map((x,j)=>j<k-1?a[j+1]-x:v+a[0]-x);
   if(new Set(g).size!==g.length)return;
   distinct++;
   const G=Math.max(...g);nonPlanarMin=Math.min(nonPlanarMin,G);
   const cover=new Uint8Array(v);
   for(const x of a)for(const y of a)if(x!==y){
    const d=(x-y+v)%v;if(cover[d])return;cover[d]=1;
   }
   planar++;
   if(G<min){min=G;witness={a,g};}
   return;
  }
  for(let j=i;j<O.length;j++)if(n+O[j].length<=k){
   picked.push(O[j]);visit(j+1,n+O[j].length);picked.pop();
  }
 }
 visit(0,0);
 return {hist,inventory,distinct,nonPlanarMin,planar,min,witness};
}

function main(emit){
 emit(JSON.stringify({test:"scores",...calc()}));
 const wheel=[7,12,2,36,1,5,4,13,3,8];
 const breaker=thirdBreaker(wheel,3);
 if(breaker.checked!==362880||breaker.passTwo!==140304||breaker.first.three.target.join()!=="7,1")throw Error("3rd witness regression");
 emit(JSON.stringify({test:"third witness",...breaker}));
 const q9=orderedCap9(15);
 const pass=[1,9,13,3,8,14,5,16,7,15];
 if(maxPrefix(3,10,14)>=91||maxPrefix(3,10,15)<91||q9.tested!==362880||q9.bestChecks!==6||
    Array.from({length:9},(_,i)=>scanOrder(pass,3,i+1)).some(r=>r.fails.length))
    throw Error("ordered cap");
 emit(JSON.stringify({test:"exact ordered relaxation",q9,pass}));
 const addr=addressQ9();
 if(addr.planar!==12||addr.min!==22||addr.nonPlanarMin!==16)throw Error("q9 coordinate census");
 emit(JSON.stringify({test:"coordinate orbit census",...addr}));
 for(const z of [[3,1],[3,2],[3,3],[3,4],[5,1],[5,2],[5,3],[7,1],[7,2]])emit(JSON.stringify({test:"raw Frobenius",...raw(...z)}));
}
main(console.log);
