import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from indbase import *
T=(81,1024,16544)
L={p:local(p,T) for p in range(1,8)}
P={p:ker([reduce(xor,((t>>(6*j))&63 for j in range(3) if p>>j&1),0) for t in T],6) for p in L}
assert [len(P[p]) for p in L]==[4,3,4,5,4,3,4]
I=set(range(1,64))
for bs in P.values():
 b=span(bs); I={v for v in I if red(v,b)==0}
assert I=={8}
expected=[]
for line in Path('input-marks.txt').read_text().splitlines():
 v=line.split(); wp=list(map(int,v[v.index('wp')+1:v.index('wp')+8])); assert sum(x.bit_count().bit_length()-1 for x in wp)==2
 for p,bs in P.items():
  reps={}
  for F in range(1,64):
   if not (F&8):continue
   key=tuple((F&x).bit_count()%2 for x in bs)
   reps.setdefault(key,F)
  for F in reps.values():
   for pol in range(4**(wp[p-1].bit_count().bit_length()-1)):
    expected.append(line+' cut '+str(p)+' '+str(F)+' '+str(pol))
actual=Path('input-cuts.txt').read_text().splitlines()
assert expected==actual,(len(expected),len(actual))
# Full local map onto Wp, and pure-label independence: independently reconstruct every cut.
for l in actual:
 spec,spaces=cutspaces(T,L,l)
 pc,F,pol=map(int,l.split()[-3:]);assert (F&8)
 for p,(bs,ys) in enumerate(spaces,1):
  assert all(red(x,span(P[p]))==0 for x in bs)
  assert len(bs)==len(P[p])-(p==pc)
  if p==pc:assert red(8,span(bs))!=0
  else:assert red(8,span(bs))==0
  for x in ys:
   assert red(x,span(L[p]))==0
print('six Wp marks; all 552 cuts in exact generation order; pure label spaces independently reconstructed')
