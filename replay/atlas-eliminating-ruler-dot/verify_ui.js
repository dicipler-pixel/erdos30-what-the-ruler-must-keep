
const vm=require("node:vm"),fs=require("node:fs"),assert=require("node:assert/strict");
const src=fs.readFileSync(process.argv[2],"utf8").split("<script>")[1].split("</script>")[0];
class El{
 constructor(){this.children=[];this.checked=false;this.value="0";this.attrs={};this.style={};this.t="";this.width=0;this.height=0;}
 set textContent(x){this.t=x;this.children=[];}get textContent(){return this.t+this.children.map(x=>x.textContent??"").join("");}
 set innerHTML(x){this.children=[];}
 setAttribute(k,v){this.attrs[k]=v;}
 append(...a){this.children.push(...a);}
 add(x){this.append(x);}
 getContext(){return new Proxy({}, {get:()=>()=>{}});}
 getBoundingClientRect(){return {width:900,height:560};}
}
const nodes={},el=id=>nodes[id]??=(new El);
const c={document:{getElementById:el,createElement:()=>new El},window:{},Option:class{constructor(text,value){this.text=text;this.value=value;}},requestAnimationFrame:()=>0,devicePixelRatio:2,setInterval:()=>1,clearInterval:()=>{}};
vm.createContext(c);vm.runInContext(src,c);const st=()=>c.window.sieve.state();
assert.equal(st().remaining,0);assert.match(el("signal").textContent,/distance 27/);assert.equal(st().proof.arcs.length,2);
el("stack").children[0].children[0].onchange();assert.equal(st().remaining,6);
el("audit").onclick();assert.equal(st().remaining,0);
el("boundary").checked=true;el("boundary").onchange();assert.equal(st().remaining,2);
el("samples").value="2";el("samples").onchange();assert.equal(st().proof.arcs.length,0);
el("linear").onclick();assert.equal(st().remaining,0);assert.match(el("signal").textContent,/Distance 15 has 2 suppliers/);
assert.match(el("signal").textContent,/1 → 16/);assert.match(el("signal").textContent,/16 → 25 → 31/);
el("boundary").checked=true;el("boundary").onchange();assert.equal(st().remaining,8);
el("audit").onclick();assert.equal(st().remaining,2);
let checks=0;
for(const mode of ["wheel","linear"]){
 el(mode).onclick();
 for(const [j,f] of c.window.sieve.data[mode].fixtures.entries()){
  el("samples").value=String(j);el("samples").onchange();
  for(let i=0;i<8;i++){
   vm.runInContext("focus="+i+";update()",c);
   const observed=st().proof.arcs.length>0||st().proof.note.includes("has 0 suppliers;");
   if(observed!==Boolean(f.failed&(1<<i)))throw Error(mode+":"+j+":"+i+" "+st().proof.note);
   checks++;
  }
 }
}
console.log("PASS: "+checks+" witness/eye checks; exact toggles and boundary counts; canvas draw API smoke check. Headless DOM simulation, not visual browser certification.");

