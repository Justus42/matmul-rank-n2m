from pathlib import Path
import tempfile,subprocess,sys,json,shutil
from collections import Counter
import os
P=Path(__file__).resolve().parent
def run(p,txt,cwd,args):
 s=cwd/p;s.write_text(txt)
 return subprocess.check_output([sys.executable,str(s),*args],cwd=cwd,text=True)
def key(r):return (r['pi'],r['kappa0'],r['j'],tuple(r['r']),tuple(r['e']),r['b'],r['D'])
with tempfile.TemporaryDirectory() as td:
 D=Path(td)
 for n in ('one.txt','two.txt','pi3marked.txt','pi4marked.txt','onewide.txt','pi4thin.txt'):shutil.copy(P/'input'/n,D/n)
 p3=(P/'input/p3_budget.py').read_text()
 p2=(P/'input/p2_budgets.py').read_text()
 p3data=[];p2data=[]
 for weaken in [False,True]:
  z=p3.replace('{0:0,11:20,12:22}','{0:0,1:2,2:4,11:20,12:22}') if weaken else p3
  stdout=run('p3.py',z,D,[str(D)])
  p3data.append([json.loads(l) for l in (D/'rest.jsonl').read_text().splitlines()])
  z=p2.replace('{0:0,11:20,12:22}','{0:0,1:2,2:4,11:20,12:22}') if weaken else p2
  stdout=run('p2.py',z,D,[str(D/'p2.rows')])
  p2data.append((D/'p2.rows').read_text().splitlines())
 a,b=({key(r):r for r in rows} for rows in p3data)
 new=sorted(set(b)-set(a));removed=sorted(set(a)-set(b))
 print('P3 original rows',Counter(k[0] for k in a),'weakened',Counter(k[0] for k in b))
 print('new rows',len(new),new,'removed',len(removed),removed)
 print('width tuples changed',sum(a[k]['width_signatures']!=b[k]['width_signatures'] for k in a.keys()&b.keys()))
 from ast import literal_eval
 def p2parse(line):
  a=line.split(' ',5);# instead parse via regex, tuples contain spaces
  import re
  m=re.fullmatch(r'(\d+) (\d+) (\([^)]*\)) (\([^)]*\)) (\d+) (.*)',line)
  assert m,line
  k,j,r,e,b,w=m.groups()
  return (int(k),int(j),literal_eval(r),literal_eval(e),int(b)),tuple(literal_eval(w))
 a,b=({k:w for k,w in map(p2parse,rows)} for rows in p2data)
 print('P2 original rows',len(a),'weakened',len(b))
 print('new rows',len(b.keys()-a.keys()),sorted(b.keys()-a.keys()),'removed',len(a.keys()-b.keys()))
 changed=[(k,len(a[k]),len(b[k])) for k in a.keys()&b.keys() if a[k]!=b[k]]
 print('width tuples changed',len(changed), sorted(changed))
 print('Caution: only numerical f replacement; inherited point-directness / e filters unchanged.')
p=(P/'input/p1_budget.py').read_text();p=p.split("if __name__")[0];a={};b={}
exec(p,a);exec(p.replace('{0:0,11:20,12:22}','{0:0,1:2,2:4,11:20,12:22}'),b)
for k in range(12):
 x=set(a['numeric'](k));y=set(b['numeric'](k))
 if x!=y:
  print('P1 k',k,len(x),len(y),'new',len(y-x));print(sorted({(j,bb,r) for j,bb,r,bt in y-x}));print('new point filtered',sum(bool(tuple(b['opts'](bt,bt,16-k,theta,True))) for j,bb,r,bt in y-x for theta in (1,2)))
