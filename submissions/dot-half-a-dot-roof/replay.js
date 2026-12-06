// SCRIPT: replay.js
"use strict";
const assert = require("node:assert/strict");
// Field generator copied from the merged Dot addressed-window replay.
const {base,v,r}=(()=>{
const q=512,v=q*q+q+1,r=3196,poly=0x8000027;
const mod=x=>((x%v)+v)%v;
function mul(a,b){
 let c=0;
 while(b){if(b&1)c^=a;a<<=1;if(a&(1<<27))a^=poly;b>>>=1;}
 return c;
}
function pow(x,a){let y=1;while(a){if(a&1)y=mul(y,x);x=mul(x,x);a>>>=1;}return y;}
const o=q*q*q-1;
assert.equal(o,7*73*262657);
for(const p of [7,73,262657]){
 for(let d=2;d*d<=p;d++)assert.notEqual(p%d,0);
 assert.notEqual(pow(2,o/p),1);
}
assert.equal(pow(2,o),1);
// The powers of x enumerate all nonzero elements, proving the quotient is a field.
function times(c){
 const t=Array.from({length:4},(_,u)=>Array.from({length:256},(_,i)=>mul(c,(i<<(u*8))>>>0)));
 return a=>t[0][a&255]^t[1][(a>>>8)&255]^t[2][(a>>>16)&255]^t[3][a>>>24];
}
const step=times(2),stepQ=times(pow(2,q)),stepQQ=times(pow(2,q*q));
const base=[];let x=1,y=1,z=1;
for(let i=0;i<v;i++){if((x^y^z)===0)base.push(i);x=step(x);y=stepQ(y);z=stepQQ(z);}
assert.equal(base.length,q+1);
return {base,v,r};
})();
const S=10n**24n;
const floor=(a,b)=>a>=0n?a/b:(a+1n)/b-1n;
const ceil=(a,b)=>-floor(-a,b);
const whole=n=>[BigInt(n)*S,BigInt(n)*S];
const add=([a,b],[c,d])=>[a+c,b+d];
const neg=([a,b])=>[-b,-a];
const sub=(x,y)=>add(x,neg(y));
const ratio=(a,b)=>[floor(a*S,b),ceil(a*S,b)];
const quint=(x,n,d=1n)=>n<0n?neg(quint(x,-n,d)):[floor(x[0]*n,d),ceil(x[1]*n,d)];
function mul([a,b],[c,d]){const p=[a*c,a*d,b*c,b*d];let lo=p[0],hi=lo;for(const f of p){if(f<lo)lo=f;if(f>hi)hi=f;}return [floor(lo,S),ceil(hi,S)];}
function div([a,b],[c,d]){if(c<=0n)throw Error("nonpositive divisor");const lo=[floor(a*S,c),floor(a*S,d)], hi=[ceil(b*S,c),ceil(b*S,d)];return [lo[0]<lo[1]?lo[0]:lo[1],hi[0]>hi[1]?hi[0]:hi[1]];}
function arctan(m){let term=m,b=whole(0);for(let j=0n;j<40n;j++){const p=ratio(1n,term*(2n*j+1n));b=add(b,j%2n?neg(p):p);term*=m*m;}return [b[0]-1n,b[1]+1n];}
const pi=sub(quint(arctan(5n),16n),quint(arctan(239n),4n));
function sc(a,b){
 if(a===0)return [whole(0),whole(1)];
 const x=quint(pi,BigInt(a),BigInt(b)), y=mul(x,x), w=neg(y);
 let sin=x,cos=whole(1),ts=x,tc=whole(1);
 for(let j=1n;j<=19n;j++){ts=quint(mul(ts,w),1n,2n*j*(2n*j+1n));tc=quint(mul(tc,w),1n,2n*j*(2n*j-1n));sin=add(sin,ts);cos=add(cos,tc);}
 return [[sin[0]-1n,sin[1]+1n],[cos[0]-1n,cos[1]+1n]];
}
function makeTable(v){
 const n=Math.floor(v/2),sin=Array(n+1),cos=Array(n+1),[ss,cc]=sc(1,v); 
 for(let x=0;x<=n;x++){let y;
 if(x%128===0)y=sc(x,v);else y=[add(mul(sin[x-1],cc),mul(cos[x-1],ss)),sub(mul(cos[x-1],cc),mul(sin[x-1],ss))];
 sin[x]=y[0];cos[x]=y[1];}
 return (n)=>{n=((n%(2*v))+2*v)%(2*v);const sn=n>v;if(sn)n=2*v-n;const cn=2*n>v;if(cn)n=v-n;return [sn?neg(sin[n]):sin[n],cn?neg(cos[n]):cos[n]];};
}
function spectra(marks,u,a,r,v,tab,K){
 const out=[];
 for(let k=1;k<=K;k++){let sin=whole(0),cos=whole(0);for(const x of marks){const t=2*((u*x)%v-a)+1;for(const y of [-t,t-2*r]){const [s,c]=tab(k*y);sin=add(sin,s);cos=add(cos,c);}}
 out.push([sin,cos]);}
 return out;
}
function evaluate(data,K,v,r,num){
 const H=K+1, O=BigInt(H);
 let total=quint(add(ratio(BigInt(r),BigInt(v)),ratio(1n,O)),BigInt(num));
 const base=div(ratio(1n,O),pi);
 for(let k=1;k<=K;k++){
 const [sin,cos]=data[k-1], z=BigInt(H-k);
 let [s,c]=sc(Math.min(k,H-k),H);
 if(2*k>H)c=neg(c);
 const A=add(base,quint(div(c,s),z,O*O));
 const B=ratio(z,O*O);
 total=add(total,sub(mul(B,cos),mul(A,sin)));
 }return total;
}

const Kmax=466, tab=makeTable(v);
const rows=[];
for (const [u,a] of [[515,261264],[1229,261662]]) {
  const data=spectra(base,u,a,r,v,tab,Kmax);
  const scan=Array.from({length:Kmax+1},(_,k)=>evaluate(data,k,v,r,base.length));
  const a465=scan[465], a466=scan[466];
  const occ=base.filter(x=>((u*x%v-a+v)%v)<r).length;
  assert.equal(occ, u===515?0:13);
  assert(scan.every(([lo,hi])=>lo<=hi&&hi>=BigInt(occ)*S));
  const passed=scan.flatMap(([,hi],k)=>hi<S?[k]:[]);
  assert.deepEqual(passed,u===515?[466]:[]);
  const min=scan.slice(0,466).reduce((j,z,k)=>z[0]<scan[j][0]?k:j,0);
  if (u===515) assert(min===465&&a465[0]>S);
  rows.push({u,a,occ,deg465:a465.map(String),deg466:a466.map(String),minLowerDegreeBefore466:min,passed});
}
// Separate phase rotation route for all exactly empty addresses.
const a0=261264, u=515, K=Kmax,H=BigInt(K+1);
const p0=div(ratio(1n,H),pi);
const fixed=Array.from({length:K},(_,i)=>{
  const k=i+1, z=H-BigInt(k);
  let [s,c]=sc(Math.min(k,K+1-k),K+1);
  if(2*k>K+1)c=neg(c);
  const A=add(p0,quint(div(c,s),z,H*H)),B=ratio(z,H*H);
  let R=whole(0),I=whole(0);
  for(const x of base){const [ss,cc]=tab(k*(2*(u*x%v-a0)+1));R=add(R,cc);I=add(I,ss);}
  return {k,A,B,R,I};
});
function rotate({R,I,k},delta){
  const [s,c]=tab(-2*k*delta);
  return [sub(mul(R,c),mul(I,s)),add(mul(I,c),mul(R,s))];
}
function roof(a){
  let z=quint(add(ratio(BigInt(r),BigInt(v)),ratio(1n,H)),BigInt(base.length));
  for(const m of fixed){
    const [ar,ai]=rotate(m,a-a0),[br,bi]=rotate(m,a-a0+r);
    z=add(z,sub(mul(m.B,add(ar,br)),mul(m.A,sub(bi,ai))));
  }
  return z;
}
const bit=new Uint8Array(v);
for(const x of base)bit[u*x%v]=1;
let count=bit.subarray(0,r).reduce((z,x)=>z+x,0), empty=0, reject=0, pass=[];
for(let a=0;a<v;a++){
 if(count===0){
  empty++;
  const [lo,hi]=roof(a);assert(lo<=hi&&hi>=0n);
  if(a===a0){const [dl,dh]=rows[0].deg466.map(BigInt);assert(lo<=dh&&dl<=hi);}
  if(hi<S)pass.push(a);else {assert(lo>S);reject++;}
 }
 count+=bit[(a+r)%v]-bit[a];
}
assert.equal(empty,416);
assert.deepEqual(pass,Array.from({length:37},(_,k)=>261247+k));
assert.equal(reject,379);

const boundary=[261246,261247,261283,261284].map(a=>{
 const [lo,hi]=evaluate(spectra(base,u,a,r,v,tab,K),K,v,r,base.length);
 const [l,h]=roof(a);
 assert(lo<=h&&l<=hi);
 const inside=a===261247||a===261283;
 assert(inside?hi<S:lo>S);
 return {a,interval:[lo,hi].map(String),certified:inside};
});
console.log(JSON.stringify({units:"10^-24",v,r,rows,sweep:{empty,certified:pass.length,first:pass[0],last:pass.at(-1),reject},boundary},null,2));
