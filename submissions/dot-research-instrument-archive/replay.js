// SCRIPT: replay.js
'use strict';
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const path = require('node:path');
const dir = process.argv[2] || path.join(__dirname, 'originals');
function scripts(name) {
  return [...fs.readFileSync(path.join(dir,name),'utf8').matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].map(m=>m[1]);
}
function run(src, context={}) {
  const c=vm.createContext(context);
  return vm.runInContext(src,c,{timeout:60000});
}
function sidon(a) {
  const seen=new Set();
  for(let j=1;j<a.length;j++) for(let i=0;i<j;i++){
    const d=a[j]-a[i]; if(d<=0 || seen.has(d)) return false; seen.add(d);
  }
  return true;
}
const ordered=scripts('Face_Lab_Ordered_Light_v1(2).html');
assert.equal(ordered.length,3);
const geometry=JSON.parse(run(ordered[0]+'\n'+ordered[1].split('\n')[0]+`
const canon=v=>v.join(','); const signed=v=>v.map(x=>x*Math.sign(v.find(x=>x)));
const unique=new Set(walls.map(w=>canon(signed(w.w))));
const normals=new Set(walls.map(({w})=>{const four=w.map(x=>4*x-w.reduce((a,b)=>a+b,0));
  const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a); return canon(signed(four).map(x=>x/four.reduce(gcd,0)));}));
JSON.stringify({supplierRecords:walls.length,distinctWalls:unique.size,normalDirections:normals.size,vertices:adaptive.vertices.length,faces:adaptive.faces.length})`));
assert.deepEqual(geometry,{supplierRecords:24,distinctWalls:19,normalDirections:17,vertices:58,faces:34});
const o={module:{exports:{}}};
run(ordered[2].split('})(globalThis);')[0]+'})(globalThis);',o);
let cases=0, triples=0;
for(const a of [[0,1,4,9],[0,2,7,13],[0,1,4,9,15,22,32,34]]) {
  assert(sidon(a));
  const want=[];
  for(let j=1;j<a.length;j++)for(let i=0;i<j;i++)want.push(a[j]-a[i]);
  const P=o.module.exports.packet(a);
  assert.deepEqual(Array.from(P.E,p=>p.d).sort((a,b)=>a-b),want.sort((a,b)=>a-b));
  for(let z=a.at(-1)+1;z<=a.at(-1)+26;z++){
    const out=o.module.exports.horizon(a,z), base=a.at(-1);cases++;
    const xs=Array.from({length:z-base},(_,i)=>i+base+1);
    assert.equal(JSON.stringify(out.admiss),JSON.stringify(xs.filter(x=>sidon([...a,x]))));
    const expected=[];
    for(let x=base+1;x<z;x++)for(let y=x+1;y<z;y++) {
      if(sidon([...a,x,y,z]))expected.push(x+','+y);
    }
    const got=out.rows.flatMap(r=>r.survivors.map(y=>r.x+','+y));
    assert.equal(JSON.stringify(got),JSON.stringify(expected));triples+=expected.length;
  }
}
assert.throws(()=>o.module.exports.horizon([0,1,2],9),/prefix already/);
console.log('Ordered light:',JSON.stringify(geometry),'horizons',cases,'valid extensions',triples,'colliding-prefix control rejected');
const hotel=scripts('Hotel_Erdos_Four_Cell_Matrix.html');
const ht=JSON.parse(run(hotel[0]+`\n(()=>{
const F=fixture(), base=inspect(F,62,40,0), shifted=inspect(F,62,40,1);
for(let L=1;L<=512;L++) {
 const a=inspect(F,L,L,0), b=inspect(F,L,L,1);
 if(a.pass!==L || b.pass!==0 || b.first!==1 || a.low.short!==b.low.short || a.high.short!==b.high.short)throw Error('shift control');
}
return JSON.stringify({marks:F.D.length,base:{pass:base.pass,chains:base.chains,short:[base.low.short,base.high.short],A:base.A,B:base.B,extras:base.extras},shifted:{pass:shifted.pass,first:shifted.first}});
})()`));
console.log('Hotel:',JSON.stringify(ht),'cutoffs 1..512 verified');
const half={module:{exports:{}}};
run(scripts('Face_Lab_34_The_Half_Tick_Exit.html')[0],half);
const h=half.module.exports, detail=h.census().map(({D,n,pairs,clear,allCornersDead})=>[D,n,pairs,clear,allCornersDead]);
assert.equal(h.paths.length,44);
console.log('Half tick: 44 routes; span/rulers/pairs/clear/all-interior-corners-blocked',JSON.stringify(detail));
const singer=scripts('Singer_Wheel_Projective_Bundle_Live_v1(2).html');
run(singer[0],{console:{log:s=>console.log('Singer:',s)}});
