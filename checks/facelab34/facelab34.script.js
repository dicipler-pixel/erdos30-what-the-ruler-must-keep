
function geom(k){const n=k-1;const ints=[];for(let l=0;l<n;l++)for(let r=l+1;r<=n;r++)ints.push([l,r]); const rows={}; const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);function add(v){const key=v.join(",");rows[key]=v;}
for(let j=0;j<n;j++)add(Array.from({length:n},(_,i)=>+(i===j)));
for(const [a,b] of ints)for(const[c,d]of ints){if(a>=c||b>=d)continue;const v=Array.from({length:n},(_,i)=>+(a<=i&&i<b)-+(c<=i&&i<d));add(v);}
const groups={};for(const v of Object.values(rows)){const s=v.reduce((a,b)=>a+b,0);let u=v.map(x=>n*x-s);const d=u.reduce(gcd,0)*Math.sign(u.find(x=>x!==0));u=u.map(x=>x/d);(groups[u.join(",")]??=[]).push(v);}
return {n,walls:Object.keys(rows).length,dirs:Object.keys(groups).length,groups};}
function survey(D){
 const marks=[0],used=new Uint8Array(D+1), all=new Map(), k=8;
 function f(next){
   if(marks.length===k-1){for(const x of marks)if(used[D-x])return;const a=[...marks,D];all.set(a.join(","),a);return;}
   for(let j=next;j<=D-(k-marks.length-1);j++){let ok=true;for(const x of marks)if(used[j-x]){ok=false;break;}if(ok){const old=marks.slice();for(const x of old)used[j-x]=1;marks.push(j);f(j+1);marks.pop();for(const x of old)used[j-x]=0;}}
 } f(1);
 function order(a){const ds=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)ds.push([a[j]-a[i],i*8+j]);return ds.sort((a,b)=>a[0]-b[0]).map(x=>x[1]).join(",");}
 let pairs=0,clear=0, basicLocked=0, allCornersDead=0, exemplars=[];
 for(const [key,A] of all){const fingerprint=order(A);
 for(let i=1;i<=4;i++)for(let j=i+1;j<=5;j++)for(let l=j+1;l<=6;l++)for(let d=0;d<8;d++){
   const idx=[i,j,l], S=idx.map((_,q)=>(d>>q&1)?1:-1);const B=A.slice();idx.forEach((x,q)=>B[x]+=S[q]); const bk=B.join(",");
   if(bk<=key||!all.has(bk))continue;
   pairs++;if(order(B)!==fingerprint)continue;clear++;
   const good=Array.from({length:8},(_,m)=>{const C=A.slice();idx.forEach((x,q)=>{if((m>>q)&1)C[x]+=S[q];});return all.has(C.join(","));});
   const seen=new Set([0]),queue=[0];for(const x of queue)for(const bit of [1,2,4]){const y=x^bit;if(!seen.has(y)&&good[y]){seen.add(y);queue.push(y);}}
   if(!seen.has(7)){basicLocked++;if(!good.slice(1,7).some(Boolean))allCornersDead++;exemplars.push([A,B,good]);}
 }}
 return {D,n:all.size,pairs,clear,basicLocked,allCornersDead,exemplars};
}
const A=[0,2,11,12,18,32,37,40], ids=[2,3,5], rows=Object.values(geom(8).groups).flat();
const dot=(v,x)=>v.reduce((s,y,i)=>s+y*(x[i+1]-x[i]),0);
const signs=rows.map(v=>Math.sign(dot(v,A)));
function marks(u){const p=A.map(x=>2*x);ids.forEach((k,i)=>p[k]+=u[i]);return p;}
function clear(u){const p=marks(u);return rows.every((v,i)=>signs[i]*dot(v,p)>0);}
const paths=[];
function walks(u,path){if(path.length===7){paths.push(path);return;}for(let i=0;i<3;i++)if(u[i]<2){const w=u.slice();w[i]++;if(clear(w))walks(w,[...path,w]);}}
walks([0,0,0],[[0,0,0]]);
const corners=Array.from({length:8},(_,m)=>[0,1,2].map(i=>2*(m>>i&1)));
const expected=[{"D":34,"n":2,"pairs":0,"clear":0,"basicLocked":0,"allCornersDead":0,"exemplars":[]},{"D":35,"n":18,"pairs":0,"clear":0,"basicLocked":0,"allCornersDead":0,"exemplars":[]},{"D":36,"n":28,"pairs":4,"clear":0,"basicLocked":0,"allCornersDead":0,"exemplars":[]},{"D":37,"n":96,"pairs":2,"clear":0,"basicLocked":0,"allCornersDead":0,"exemplars":[]},{"D":38,"n":182,"pairs":22,"clear":0,"basicLocked":0,"allCornersDead":0,"exemplars":[]},{"D":39,"n":384,"pairs":50,"clear":0,"basicLocked":0,"allCornersDead":0,"exemplars":[]},{"D":40,"n":758,"pairs":188,"clear":2,"basicLocked":2,"allCornersDead":2,"exemplars":[[[0,2,11,12,18,32,37,40],[0,2,12,13,18,33,37,40],[true,false,false,false,false,false,false,true]],[[0,3,7,22,27,28,38,40],[0,3,8,22,28,29,38,40],[true,false,false,false,false,false,false,true]]]}];
if(geom(5).walls!==19 || geom(5).dirs!==17 || paths.length!==44 || corners.map(clear).join()!=='true,false,false,false,false,false,false,true')throw Error('Face calibration failed');
function census(){const data=expected.map(x=>survey(x.D));if(JSON.stringify(data)!==JSON.stringify(expected))throw Error('Census mismatch');return data;}
if(typeof module!=='undefined')module.exports={census,paths,geom};
if(typeof document!=='undefined'){
const el=id=>document.getElementById(id);const S=el('cube'),C=el('controls');let stage=0;
function proj(u){return [139+47*u[0]-36*u[1],255-18*u[0]-23*u[1]-61*u[2]];}
function svg(name,attrs){const o=document.createElementNS('http://www.w3.org/2000/svg',name);for(const [k,v] of Object.entries(attrs))o.setAttribute(k,v);S.append(o);return o;}
function line(a,b,color,w){const [x1,y1]=proj(a),[x2,y2]=proj(b);return svg('line',{x1,y1,x2,y2,stroke:color,'stroke-width':w});}
function fmt(v,s){return v.flatMap((x,i)=>x===s?['g'+(i+1)]:[]).join(' + ')||'0';}
function show(u){S.replaceChildren();for(let m=0;m<8;m++)for(let j=0;j<3;j++)if(!(m>>j&1))line(corners[m],corners[m|1<<j],'#526480',1.4);
const route=paths[0];for(let i=1;i<route.length;i++)line(route[i-1],route[i],'#b8e7a2',2.7);line(corners[0],corners[7],'#69b6db',1.4).setAttribute('stroke-dasharray','7 5');
for(let m=0;m<8;m++){const v=corners[m];const [cx,cy]=proj(v);const o=svg('circle',{cx,cy,r:7,fill:clear(v)?'#8bf0d6':'#ff8295',stroke:'#141728','stroke-width':2,role:'button',tabindex:0,'aria-label':'Corner '+v.join(' ')});o.style.cursor='pointer';o.onclick=()=>show(v);o.onkeydown=e=>{if(e.key==='Enter'||e.key===' ')show(v);};}
const [cx,cy]=proj(u);svg('circle',{cx,cy,r:11,fill:'none',stroke:'#fff1bd','stroke-width':2,'pointer-events':'none'});
const p=marks(u), hit=rows.filter(v=>dot(v,p)===0);
el('read').innerHTML='<code>'+p.map(x=>x/2).join(', ')+'</code><p class="'+(hit.length?'bad':'good')+'">'+(hit.length?'Wall hit: '+hit.map(v=>fmt(v,1)+' = '+fmt(v,-1)).join('; '):'Clear: all signed walls retain their side.')+'</p><p class="note">Green: half-tick route. Blue dashed: straight route. Select any red corner to read its wall.</p>';
}
function btn(label,fn){const b=document.createElement('button');b.textContent=label;b.onclick=fn;C.append(b);}
btn('Start',()=>{stage=0;show(paths[0][stage]);});btn('Next half-tick',()=>{stage=(stage+1)%7;show(paths[0][stage]);});btn('Finish',()=>{stage=6;show(paths[0][stage]);});show(corners[0]);
el('sizes').textContent='Marks    Walls    Directions    Oriented faces\n'+[4,5,6,7,8].map(k=>{const g=geom(k);return [k,g.walls,g.dirs,2*g.dirs].map((x,i)=>String(x).padEnd([9,9,14,0][i])).join('');}).join('\n');
function report(data){el('out').textContent='Span    Rulers    Triple pairs    Straight clear    All six corners blocked\n'+data.map(z=>[z.D,z.n,z.pairs,z.clear,z.allCornersDead].map((x,i)=>String(x).padEnd([8,10,16,18,0][i])).join('')).join('\n');}
report(expected);el('run').onclick=()=>report(census());
}
