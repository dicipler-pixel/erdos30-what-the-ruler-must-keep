
"use strict";
const assert=(x,m)=>{if(!x)throw Error(m||"failed")};
function isqrt(n){let x=Math.floor(Math.sqrt(n));while((x+1)**2<=n)x++;while(x*x>n)x--;return x}
function hbound(L){let n=Math.floor((1+isqrt(1+8*L))/2);
 for(let t=1;t<Math.min(n,2*isqrt(isqrt(L))+4);t++){
  const m=Math.floor((isqrt(1+4*L*t*(t+1))-1)/2);
  n=Math.min(n,Math.max(t,Math.floor((m+t*(t+1)/2)/t)));
 }
 return n-1;
}
function twice(t,H,K){
 const d=K-H;
 return t<=H?t*(t+1):t<=K?2*H*t-H*(H-1):(t+1)*K-d*(d+1);
}
function caps(L){const H=hbound(L);return [H,Math.min(2*H,Math.max(H,hbound(2*L)))]}
function joint(t,H,K,prune=true){
 const n=t+1,r=[];let best=-1,witness=null,nodes=0;
 function go(i,left,sum){
  nodes++;
  if(i===n){if(sum>best){best=sum;witness=r.slice()}return}
  while(left<i && r[left]<i)left++;
  const hi=Math.min(t,i+H,left+K);
  const lo=i?Math.max(i,r[i-1]):i;
  if(lo>hi)return;
  if(prune){
   let ub=sum+hi-i;
   for(let j=i+1;j<n;j++)ub+=Math.min(t-j,H);
   if(ub<=best)return;
  }
  for(let right=hi;right>=lo;right--){r[i]=right;go(i+1,left,sum+right-i);}
 }
 go(0,0,0);
 return {t,H,K,prior:Math.floor(twice(t,H,K)/2),best,witness,nodes};
}
let controls=0;
for(let t=1;t<=8;t++)for(let H=1;H<=t;H++)for(let K=H;K<=2*H;K++){
 assert(joint(t,H,K).best===joint(t,H,K,false).best,"prune mismatch"); controls++;
}
console.log("DFS with/without pruning controls:",controls);
console.log("joint cap witness:",JSON.stringify(joint(21,14,19)));
let count=0;
for(let L=1;L<=4096;L++){
 const [H,K]=caps(L);
 const cannot=s=>{if(!s)return true;const t=Math.min(s,K);return s*twice(t,H,K)<2*L*t&&twice(s,H,K)<2*L;};
 let first=160,prev=true;
 for(let s=0;s<160;s++){
  const v=cannot(s);
  assert(prev||!v,"nonmonotone");
  if(!v && first===160)first=s;
  prev=v;count++;
 }
 let lo=0,hi=160;
 while(lo<hi){const m=(lo+hi)>>1;if(cannot(m))lo=m+1;else hi=m;}
 assert(lo===first,"binary and linear disagree");
}
console.log("binary-search monotonicity controls:",count);
let trigger=null;
for(let L=1;L<=152629;L++){
 const [H,K]=caps(L);const n=Math.floor(twice(K,H,K)/2);
 if(L>n){trigger={L,H,K,capAtK:n};break}
}
assert(trigger!==null);
console.log("first possible joint-cap effect:",JSON.stringify(trigger));
