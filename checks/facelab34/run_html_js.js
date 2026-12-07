// Runs Dot's own script headlessly (document undefined => module.exports branch) and prints what the page would display.
const m = require('./facelab34.script.js'); // extracted verbatim from facelab34.html
const t=Date.now();
const data = m.census();   // throws if recompute != the hardcoded 'expected' table
console.log(JSON.stringify(data.map(z=>({D:z.D,n:z.n,pairs:z.pairs,clear:z.clear,allCornersDead:z.allCornersDead}))));
console.log('routes', m.paths.length, 'geom sizes', [4,5,6,7,8].map(k=>{const g=m.geom(k);return [k,g.walls,g.dirs]}).join(' | '));
console.log('ms',Date.now()-t);
