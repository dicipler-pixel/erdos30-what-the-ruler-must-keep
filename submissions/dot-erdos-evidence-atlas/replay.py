# SCRIPT: replay.py
from pathlib import Path
from collections import Counter
from itertools import combinations
import json,csv,sys,re
D=Path(__file__).resolve().parent
def read(name):return json.loads((D/(name+'.json')).read_text(encoding='utf-8'))
def rows(f):return list(csv.DictReader((D/f).read_text(encoding='utf-8').splitlines()))
def check(ok):
 if not ok:raise SystemExit('FAIL inventory check')
a=read('records')
check(json.loads((D/'Atlas.html').read_text(encoding='utf-8').split('<script id="atlasData" type="application/json">')[1].split('</script>')[0])==a)
check(len(a)==440 and all(all(x.get(k) for k in ('title','area','status','result','source')) and x['source'].startswith('https://github.com/') for x in a))
print('Map records',len(a),'main',len(read('mainmath')),'lane observations',len(read('lanes')))
p=read('prs')
def valid(pr):return sorted(x['number'] for x in pr)==list(range(2,70))
check(valid(p) and not valid(p[:-1]+p[:1]))
print('PR states',sorted(Counter(x['state'] for x in p).items()))
b=read('branches');s=read('sweep')
check(len(set(x['branch'] for x in b))==52 and [(x['branch'],x['sha']) for x in s]==[(x['branch'],x['sha']) for x in b])
if len(sys.argv)>1:
 other=json.loads(Path(sys.argv[1]).read_text())
 def signature(v):return [(x['branch'],x['sha'],x['paths'],[(k,x[k][0],x[k][2]) for k in ('manifests','layout','atlas') if k in x]) for x in v]
 check(signature(s)==signature(other))
for name in ('manifests','layout','atlas'):
 print(name,sorted(Counter((x[name][0],x[name][2]) for x in s if name in x).items()))
snap=rows('snapshots.csv');occ=Counter();keys=set();blobs=set()
for f in sorted(D.glob('paths-*.csv')):
 for x in rows(f.name):
  k=x['path'],x['object'];check(k not in keys and re.fullmatch('[0-9a-f]{40}',k[1]));keys.add(k);blobs.add(k[1])
  ids=x['snapshots'].split();check(len(ids)==len(set(ids)));occ.update(ids)
check(len(snap)==54 and occ==Counter({x['index']:int(x['paths']) for x in snap}))
check([x['revision'] for x in snap[:52]]==[x['sha'] for x in b])
check([x['paths'] for x in s]==[int(x['paths']) for x in snap[:52]])
print('Snapshots',len(snap),'occurrences',sum(occ.values()),'path-object pairs',len(keys),'objects',len(blobs))
def dist(t):return sorted(y-x for x,y in combinations(t,2))
def ok(t):return len(set(dist(t)))==len(dist(t))
t=[0,1,4,9,15,22,32,34];check(ok(t) and not ok(t[:-1]+[33]))
u=[0,1,4,10,12,17];v=[0,1,8,11,13,17];check(ok(u) and dist(u)==dist(v) and v!=u and v!=[17-i for i in reversed(u)])
print('PASS census, duplicate PR, span 34, collision and equal-distance controls')
