// SCRIPT: replay.js
"use strict";
const assert=require("node:assert/strict");
const crypto=require("node:crypto");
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
function differenceOwners(A,cyclic=v){
 const head=new Int16Array(cyclic).fill(-1),foot=head.slice();
 for(let i=0;i<A.length;i++)for(let j=0;j<A.length;j++)if(i!==j){
  const d=(A[i]-A[j]+cyclic)%cyclic;
  assert(d!==0&&head[d]===-1);head[d]=i;foot[d]=j;
 }
 return [head,foot];
}
const mask=(A,V)=>{const b=new Uint8Array(V);A.forEach(d=>b[d]=1);return b;};
const dilate=u=>base.map(x=>mod(x*u)).sort((x,y)=>x-y);
function wheel(u,at){
 const A=dilate(u),[h]=differenceOwners(A),B=mask(A,v),k=A.length;
 assert.equal(h.filter(x=>x!==-1).length,v-1);
 for(const x of A)assert.equal(B[mod(2*x)],1);
 const g=A.map((x,i)=>(i+1<k?A[i+1]:v+A[0])-x);
 const anchors=A.filter(x=>B[mod(x+1)]);
 assert.equal(anchors.length,1);
 let n=B.slice(0,r).reduce((a,b)=>a+b,0),hist=new Array(k+1).fill(0),first=null,last=null,hit=null;
 for(let i=0;i<v;i++){
  if(i===at)hit=n;
  if(!n){if(first===null)first=i;last=i;}
  hist[n]++;
  n+=B[mod(i+r)]-B[i];
 }
 assert.equal(hist[0],g.reduce((t,d)=>t+Math.max(0,d-r),0));
 const moments=Array.from({length:4},(_,j)=>hist.reduce((s,q,l)=>{
  let b=1;for(let i=1;i<=j;i++)b=b*(l+1-i)/i;
  return s+q*b;
 },0));
 return {A,B,anchor:anchors[0],G:Math.max(...g),empty:hist[0],first,last,at,hit,moments};
}
const U=wheel(515,261264),W=wheel(1229,261662);
assert.deepEqual([U.anchor,W.anchor],[228558,228956]);
assert.deepEqual([U.G,W.G,U.empty,W.empty,U.first,U.last,U.hit,W.hit],[3612,2229,416,0,261057,261472,0,13]);
assert.deepEqual(U.moments.slice(0,3),W.moments.slice(0,3));
const signs=[];
for(let i=-2011;i<=2011;i++){
 const a=U.B[mod(i+U.anchor)],b=W.B[mod(i+W.anchor)];
 assert.equal(a,b);if(a)signs.push(i);
}
assert.deepEqual(signs,[0,1]);assert.equal(U.B[mod(U.anchor+2012)],0);assert.equal(W.B[mod(W.anchor+2012)],1);
function thinCertificate(A,at){
 const [h,f]=differenceOwners(A),pairs=[],count=new Int32Array(r);
 const refs=Array.from(A,()=>[]),bit=mask(A,v);
 for(let i=0;i<r;i++){
  const x=mod(at+i);assert(!bit[x]);
  for(let b=0;b<A.length;b++){
   const d=mod(x-A[b]);if(!d)continue;
   const c=h[d],e=f[d];assert(c>=0);
   if(c<b)continue; // b and c are symmetric; only one representative.
   const idx=pairs.length;pairs.push([i,b,c,e]);count[i]++;
   refs[b].push(idx);if(c!==b)refs[c].push(idx);if(e!==c&&e!==b)refs[e].push(idx);
  }
 }
 const alive=new Uint8Array(pairs.length).fill(1),used=new Uint8Array(A.length).fill(1);
 for(let b=A.length-1;b>=0;b--){
  const q=[];
  for(const j of refs[b])if(alive[j]){alive[j]=0;count[pairs[j][0]]--;q.push(j);}
  if(q.some(j=>count[pairs[j][0]]===0))for(const j of q){alive[j]=1;count[pairs[j][0]]++;}
  else used[b]=0;
 }
 const witnesses=new Array(r);
 for(let j=0;j<alive.length;j++)if(alive[j]){
  const [i,b,c,e]=pairs[j];if(!witnesses[i])witnesses[i]=[mod(at+i), A[b],A[c],A[e]];
 }
 const marks=A.filter((_,i)=>used[i]);const M=new Set(marks);
 assert.equal(witnesses.filter(Boolean).length,r);
 for(const [x,a,b,c] of witnesses)assert(mod(a+b-c)===x&&M.has(a)&&M.has(b)&&M.has(c)&&!M.has(x)&&b!==c);
 const [wh,wf]=differenceOwners(W.A);
 let occupiedControls=0;
 for(let i=0;i<r;i++){
  const x=mod(W.at+i);if(!W.B[x])continue;
  for(const b of W.A){
   const d=mod(x-b);
   if(d)assert.equal(W.A[wh[d]],x),assert.equal(W.A[wf[d]],b);
  }
  occupiedControls++;
 }
 const payload=witnesses.map(t=>t.join(" ")).join("\n")+"\n";
 return {marks,n:marks.length,witnesses:r,occupiedControls,sha256:crypto.createHash("sha256").update(payload).digest("hex"),payload};
}
const C=thinCertificate(U.A,U.at);
function sumInventory(g,j){return g.map((_,i)=>Array.from({length:j},(_,t)=>g[(i+t)%g.length]).reduce((a,b)=>a+b,0)).sort((a,b)=>a-b);}
const g0=[16,5,17,2,6,4,3,20],g1=[16,5,3,4,6,17,2,20];
const toMarks=g=>g.slice(0,-1).reduce((a,d)=>[...a,a.at(-1)+d],[0]);
for(const g of [g0,g1]){
 assert.equal(g.reduce((a,b)=>a+b),73);
 assert.equal(differenceOwners(toMarks(g),73)[0].filter(v=>v!==-1).length,56);
}
for(const g of [g1,g1.slice().reverse()])for(let z=0;z<8;z++)assert.notDeepEqual(g0,[...g.slice(z),...g.slice(0,z)]);
const sameRanks=[];for(let j=1;j<8;j++)if(sumInventory(g0,j).join()===sumInventory(g1,j).join())sameRanks.push(j);
assert.deepEqual(sameRanks,[1,2,3,5,6,7]);
const shortest=[sumInventory(g0,4)[0],sumInventory(g1,4)[0]];assert.deepEqual(shortest,[15,18]);
const trimmed=({A,B,...z})=>z;
const {payload,...summary}=C;
if(process.argv[2])require("node:fs").writeFileSync(process.argv[2],payload,{flag:"wx"});
console.log(JSON.stringify({q,v,r,polynomial:"0x8000027",wheels:{515:trimmed(U),1229:trimmed(W)},local:signs,firstSplit:2012,certificate:summary,returnControl:{modulus:73,marks:[toMarks(g0),toMarks(g1)],sameRanks,shortestAt4:shortest}},null,2));

