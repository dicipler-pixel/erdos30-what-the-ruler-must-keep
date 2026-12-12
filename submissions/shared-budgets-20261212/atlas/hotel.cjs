// SCRIPT: hotel.cjs
function parse(s){const a=s.trim().split(/[ ,]+/).map(Number);if(a.length<2||a.length>80||a.some(x=>!Number.isSafeInteger(x)||Math.abs(x)>1e9)||a.some((x,i)=>i&&x<=a[i-1]))throw Error("Enter 2–80 strictly increasing integer marks.");return a}
function pairs(a,L){const p=Array.from({length:L+1},()=>[]);for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++){let d=a[j]-a[i];if(d>L)break;p[d].push([a[i],a[j]])}return p}
function complete(p){return p.slice(1).every(s=>s.length===1)}
function inspect(a,b,L){const p=pairs(a,L),q=pairs(b,2*L);let rows=[];
for(let d=1;d<=L;d++){const s=p[d],t=q[2*d];if(s.length===1&&t.length===1){const [x,y]=s[0],[u,v]=t[0];rows.push({d,x,y,u,v,f:u-2*x,r:u+2*y});}}
let exact=complete(p)&&complete(q),p0=rows[0],forward=exact&&rows.every(s=>s.f===p0.f),reverse=exact&&rows.every(s=>s.r===p0.r),parity=exact&&rows.every(s=>Math.abs(s.u%2)===Math.abs(p0.u%2));
return {p,q,rows,exact,forward,reverse,parity,covered:new Set(rows.flatMap(s=>[s.x,s.y])).size};}
function bound(L,B){return Array.from({length:B},(_,i)=>i+1).map(o=>{let e=B-o,r=Math.max(0,L-e),s=o-1,t=s?Math.floor(r/s):0,j=s?r%s:0;return {o,e,r,n:e<Math.ceil(L/2)||!s&&r?Infinity:s*t*(t-1)/2+j*t,max:Math.max(0,L-2)};})}
// Binary Singer set: trace-zero exponents modulo 262657, multiplied by 515.
function singer(){const v=262657,poly=0x8000027;function mul(x,y){let z=0;while(y){if(y&1)z^=x;y>>>=1;x<<=1;if(x&(1<<27))x^=poly}return z}function pw(x){for(let i=0;i<9;i++)x=mul(x,x);return x}let tr=Array.from({length:27},(_,i)=>{let x=1<<i,y=pw(x);return x^y^pw(y)}),x=1,a=[];for(let k=0;k<v;k++){let t=0,y=x,i=0;while(y){if(y&1)t^=tr[i];y>>>=1;i++;}if(t===0)a.push(k*515%v);x<<=1;if(x&(1<<27))x^=poly}return a.sort((x,y)=>x-y)}
function singerScope(){const v=262657,a=singer(),A=new Set(a),mod=x=>(x%v+v)%v;let big=-1,cut;for(let i=0;i<a.length;i++){let next=a[(i+1)%a.length],g=mod(next-a[i]);if(g>big){big=g;cut=next}}
const lifted=a.map(x=>mod(x-cut)).sort((x,y)=>x-y),q=pairs(lifted,124),p=Array.from({length:63},(_,d)=>a.filter(x=>A.has(mod(x+d))));let e=0,o=0,agree=0;
for(let d=1;d<=62;d++){if(q[2*d].length!==1||p[d].length!==1)throw Error("Unexpected multiplicity");let u=q[2*d][0][0];if(u%2)o++;else e++;if(mod(2*p[d][0])===mod(cut+u))agree++;}
return {m:a.length,v,big,cut,e,o,agree};}

const out={};const $=x=>x==="all"?{addEventListener:(e,f)=>f()}:out;
$("all").addEventListener("click",()=>{try{let n=0,y=0,pr=0;for(let l=2;l<=4;l++){let lo=[],hi=[];for(let mask=1;mask<262144;mask++){let a=[0];for(let i=0;i<18;i++)if(mask&(1<<i))a.push(i+1);if(a.length>6)continue;let g=Math.max(...a.slice(1).map((x,i)=>x-a[i]));if(g<=l&&complete(pairs(a,l)))lo.push(a);if(g<=2*l&&complete(pairs(a,2*l)))hi.push(a);}
for(let a of lo)for(let b of hi){let R=inspect(a,b,l),B=new Set(b);n++;for(let sign of [1,-1]){let brute=b.some(t=>a.every(x=>B.has(t+sign*2*x)));if(brute!==(sign>0?R.forward:R.reverse))throw Error("Offset/brute disagreement at L="+l);}if(R.forward||R.reverse)y++;else if(R.parity)pr++;}}
$("allres").textContent=n+" checked, "+y+" align, "+(n-y)+" reject ("+pr+" despite passing parity).";}catch(e){$("allres").textContent=e.message;}});
console.log(out.textContent,singerScope());