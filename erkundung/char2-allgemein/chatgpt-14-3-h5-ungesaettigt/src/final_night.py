import sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from check import ckrow,bas
from rest import orbitkey
from uone import wfdata,par
from collections import Counter
BASE=Path(__file__).resolve().parents[1]
def read(f):return [json.loads(l)for l in open(BASE/f)]
S={};hist=Counter()
for eq,nm,i,a,k,L,sing,duo in read('ref/scalar-orbits.jsonl'):
 P,Q,e,B,w,ts,n,C=ckrow(a,0);key=orbitkey(P,Q,e,B,w,ts,C,k,5,tuple(L));assert not sing
 D={tuple(map(tuple,x))for x in duo};forbid=[x for x in D if x[0]==x[1]];assert not forbid
 V=sorted({v for xy in D for v in xy});assert not any(all((a,b)in D for a,b in itertools.combinations(p,2))for p in itertools.combinations(V,4))
 if len(L)==9:assert not duo
 S[key]=(sing,duo);hist[(eq,k,17-len(L))]+=1
assert len(S)==206
print('scalar orbit verification',sorted(hist.items()))
inputs={(eq,nm,i):a for eq in (0,1)for nm,i,a,R in read(f'input/final-u0-{eq}.jsonl')}
def key(eq,nm,i,k,L):
 a=inputs[eq,nm,i];P,Q,e,B,w,ts,n,C=ckrow(a,0);return orbitkey(P,Q,e,B,w,ts,C,k,5,tuple(L))
slots={key(eq,nm,i,k,L):not res for eq,nm,i,k,L,res in read('ref/slots9.jsonl')};assert len(slots)==36 and all(slots.values())
M10=read('ref/relation10.jsonl');assert len(M10)==52 and all(a[8]in (10,11) and sum(a[6])-a[8]==9 and not any(a[9])for a in M10)
M9=read('ref/relation9.jsonl');assert len(M9)==2 and all(a[8]==9 and sum(a[6])==17 and not any(a[9])for a in M9)
# independent exhaustive small quotient confirmations: every row passed to the C++ test was excluded.
# qrel is an optional cross-check; primary proof uses the clique bound, not these outputs.
D0={key(eq,nm,i,k,L):v for eq,nm,i,k,L,v in read('ref/defect-direct.jsonl')};assert len(D0)==94
R10={}
for eq,k in ((1,0),(0,1)):
 for nm,i,k,L,v in read(f'ref/rank10-{eq}-{k}.jsonl'):R10[key(eq,nm,i,k,L)]=v
assert all(v=='out'for v in R10.values())
Rlo={key(0,nm,i,k,L):v for nm,i,k,L,v in read('ref/ranklo-fast-0-0.jsonl')};Rraw={}
for k,file in ((0,'ref/rawlo-0.jsonl'),(1,'ref/rawlofast-1.jsonl')):
 for nm,i,k,L,v in read(file):Rraw[key(0,nm,i,k,L)]=v
UJ={}
for a,L,res in read('ref/u8joint.jsonl'):
 P,Q,e,B,w,ts,n,C=ckrow(a,0);key0=orbitkey(P,Q,e,B,w,ts,C,1,5,tuple(L));UJ[key0]=not res
assert len(UJ)==2 and all(UJ.values())
M8={(tuple(L),tuple(U))for a,L,Us in read('ref/u8-models.jsonl')for U in Us};T8={(tuple(L),tuple(U)):v for a,L,U,v in read('ref/u8raw-tested.jsonl')};J8={(tuple(L),tuple(U)):v for a,L,U,v in read('ref/u8joint-tested.jsonl')}
assert len(M8)==70 and set(T8)==M8 and all(v in ('out','pass')for v in T8.values());assert len(J8)==6 and set(J8)=={k for k,v in T8.items()if v=='pass'} and all(v=='out'for v in J8.values())
print('exact U coverage',len(T8),len(J8),'all final joint out')
# Verify old mandatory subspaces W are derived from actual selected keys, so orbit coalescing loses no extra input.
ct=Counter();rest=[]
for eq in (1,0):
 for nm,i,a,R in read(f'input/final-u0-{eq}.jsonl'):
  P,Q,e,B,w,ts,n,C=ckrow(a,0);out=[]
  for row in R:
   k,L,model=row[0][:3];kap=17-len(L);ky=key(eq,nm,i,k,L);assert ky in S
   nm0,r,D,h,W=model;D=tuple(tuple(x)for x in D);W7,_=wfdata(e,C,n,tuple(L),D,2);F=[f for f in range(1,8)if not par(f&P)and not any(par(f&q)for q in Q)];assert tuple(map(tuple,W))==tuple(W7[f-1]for f in F)
   if kap==10:
    # rank nine all out by relation10 + scalar clique; rank ten via exact D and rank10 test.
    if k==0 and D0.get(ky)=='out':v='defect'
    elif R10.get(ky)=='out':v='rank10'
    else:v='rest'
   elif kap==9:
    assert slots[ky] # relation branch excluded
    v='ranklo'if k==0 and Rlo.get(ky)=='out'else 'rawlo'if Rraw.get(ky)=='out'else 'rest'
   elif kap==8:
    v='rawlo'if Rraw.get(ky)=='out'else 'u8joint'if UJ.get(ky)else 'rest'
   else:raise AssertionError(kap)
   ct[(eq,k,kap,v)]+=1
   if v=='rest':out.append(row)
  if out:rest.append((eq,nm,i,a,out))
print('final branch counts',sorted(ct.items()));print('total branches',sum(ct.values()),'remaining masks',len(rest),'branches',sum(len(x[-1])for x in rest))
assert sum(ct.values())==1040 and not rest
with open(BASE/'ref/final-night.jsonl','w')as f:
 for x in rest:print(json.dumps(x,separators=(',',':')),file=f)
