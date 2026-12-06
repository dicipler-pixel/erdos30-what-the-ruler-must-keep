"use strict";
const q=32768,v=q*q+q+1,k=q+1,M=11748240,G=1200222;
function orbit(x){
 const start=x<0?x+v:x;
 let y=start,lo=start;
 do{y*=2;if(y>=v)y-=v;if(y<lo)lo=y;}while(y!==start);
 return lo;
}
function count(a,b){
 const z=new Set();
 for(let x=a+1;x<b;x++)if(x!==0)z.add(orbit(x));
 return z;
}
const a=-74499,b=1125723,sa=(v+a)/2,sb=(v+b)/2;
const Z=count(a,b), S=count(sa,sb);
const O=new Set();
for(let x=a+2;x<b;x+=2)O.add(orbit(x));
if(Z.size!==S.size||Z.size!==O.size)throw Error("orbit counts differ");
for(const x of Z)if(!S.has(x)||!O.has(x))throw Error("orbit sets differ");
const generic=179587290,c=v/73;
console.log({
  central:Z.size, sister:S.size, oddAddresses:(b-a)/2-1,
  translated:count(generic,generic+G).size,
  periodNineCenter:count(c-G/2,c+G/2).size,
  iidMeanExceedance:M*k*Math.exp(-G*k/v)
});
