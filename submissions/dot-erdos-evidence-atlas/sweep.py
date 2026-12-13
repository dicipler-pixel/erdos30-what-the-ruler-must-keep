# SCRIPT: sweep.py
import json,subprocess as sp,pathlib as pl,tempfile,concurrent.futures,os,sys
P=pl.Path
base="b67e016e50e4c97a6abc31142e183f3842e4b319"
gate="38eb0b5f17f78efbed80a5e01aa85c94f1308850"
def git(*args):return sp.check_output(['git',*args],text=True).strip()
def run(d):
 name=d['branch'];sha=d['sha']
 with tempfile.TemporaryDirectory() as tmp:
  env=dict(os.environ,GIT_DIR=tmp,GIT_OBJECT_DIRECTORY=git('rev-parse','--absolute-git-dir')+'/objects',GIT_WORK_TREE=os.getcwd(),PYTHONDONTWRITEBYTECODE='1')
  (P(tmp)/'HEAD').write_text(sha+'\n');(P(tmp)/'refs').mkdir();(P(tmp)/'objects').mkdir()
  assert sp.check_output(['git','rev-parse','HEAD'],env=env,text=True).strip()==sha
  def test(file,*args):
   a=sp.run([sys.executable,str(checks/file),*args],env=env,stdout=sp.PIPE,stderr=sp.STDOUT,text=True)
   return [a.returncode, [s[:280] for s in a.stdout.splitlines() if 'FAIL' in s or 'Error' in s][:8],a.stdout.count('PASS')]
  r={'branch':name,'sha':sha,'paths':len(git('ls-tree','-r','--name-only',sha).splitlines()),'manifests':test('check_manifests.py',sha)}
  if git('rev-list','--count',base+'..'+sha)!='0':
   r['layout']=test('check_branch_layout.py',base,sha)
   r['atlas']=test('preflight.py','erdos',git('merge-base',base,sha))
  print(name,[(k,v[0]) for k,v in r.items() if type(v)==list],flush=True)
  return r
if __name__=='__main__':
 rows=json.loads((P(__file__).parent/'branches.json').read_text())
 with tempfile.TemporaryDirectory() as path:
  checks=P(path)
  for f in ['check_manifests.py','check_branch_layout.py','atlas/atlas_gate.py','atlas/preflight.py']:
   (checks/P(f).name).write_text(git('show',(gate if '/' in f else base)+':tools/checks/'+f)+'\n')
  with concurrent.futures.ThreadPoolExecutor(4) as ex: results=list(ex.map(run,rows))
  print(json.dumps(results,ensure_ascii=False),file=open('sweep.json','w'))
