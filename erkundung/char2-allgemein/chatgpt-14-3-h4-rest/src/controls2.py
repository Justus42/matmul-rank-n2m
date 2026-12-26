import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pilot import KEYS,rank
from globaltest import *
from planespilot import Ws,wd,con
root=Path(__file__).resolve().parents[1]
def firstcase(src,dst,fixed=False):
 with open(src)as f:
  h=f.readline();a=list(map(int,h.split()));Z=[h,f.readline(),f.readline(),f.readline()]
  if fixed:
   # h, U, rb, W, number raw basis rows
   n=f.readline();Z.append(n);Z.extend(f.readline()for _ in range(int(n)))
  Z.extend(f.readline()for _ in range(a[2]));n=f.readline();Z.append(n);Z.extend(f.readline()for _ in range(int(n)))
  Path(dst).write_text(''.join(Z))
def fixedcases():
 F={int(l.split()[0]):l.split()[1]for l in open(root/'work/fixed.out')}
 with open(root/'work/fixed.in')as f,open(root/'work/fixedexact.in','w')as O:
  while True:
   h=f.readline()
   if not h:break
   a=list(map(int,h.split()));Z=[h,f.readline(),f.readline(),f.readline()]
   n=f.readline();Z.append(n);Z.extend(f.readline()for _ in range(int(n)))
   Z.extend(f.readline()for _ in range(a[2]));n=f.readline();Z.append(n);Z.extend(f.readline()for _ in range(int(n)))
   if F[a[0]]!='OUT':O.write(''.join(Z));break
def independent_rank(vs):
 B={}
 for v in vs:
  while v:
   p=v&-v
   if p not in B:B[p]=v;break
   v^=B[p]
 return len(B)
if sys.argv[1]=='prepare':
 firstcase(root/'work/price.in',root/'work/control-price.in')
elif sys.argv[1]=='price':
 a=(root/'work/control-price.out').read_text().split();b=(root/'work/control-price-nod.out').read_text().split()
 assert a[:2]==['1','OUT'] and b[:2]==['1','PASS'] and any(x.startswith('Dslot=')for x in a)
 print('price graph 1: original OUT, without D PASS; falsification detected')
elif sys.argv[1]=='fixed':
 fixedcases()
 i,r,j,P,Us=next(map(json.loads,open(root/'work/plane-pilot1.jsonl')))
 assert len(Us)==1
 U=tuple(Us[0]);a=dict(map(json.loads,open(root/'input/rest.jsonl')))[i];W=Ws(a,r[3])
 assert independent_rank(U)==13
 ds=[]
 for f in range(1,8):
  V=tuple(embed(x,5,2)for x in W[f-1]);Z=U+V
  R=tuple(tn(p,con(f,x,5),5)for x in U for p in (1,2,4))
  assert independent_rank(Z+R)==independent_rank(Z)
  ds.append(independent_rank(Z))
 print('fixed U independent KM ranks',ds,'normal rank',independent_rank(wd(p,x,5)for p in (1,2,4)for x in U))
