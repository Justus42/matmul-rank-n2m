import json,itertools,collections
from pathlib import Path
BASE=Path(__file__).resolve().parent.parent
KEYS=[((p,q,p^q),(a,b,a^b))for p,q in itertools.permutations(range(1,8),2)for a,b in itertools.product(range(4),repeat=2)if a or b]
TYPES=[(0,0),(1,0),(0,1),(1,1),(1,2)]
def basis(vs):
 b={}
 for x in vs:
  while x:
   i=x.bit_length()-1
   if i in b:x^=b[i]
   else:b[i]=x;break
 return tuple(b[i] for i in sorted(b,reverse=True))
def rank(vs):return len(basis(vs))
def tn(p,v,d=2):return sum(v<<(d*i) for i in range(3) if p>>i&1)
def par(x):return x.bit_count()%2
def triple(v,p):return next((r for r in range(4) if tn(p,r)==v),None)
def pointnorm(p,q):return next(f for f in range(1,8) if not par(f&p) and not par(f&q))
def masks():
 for i,l in enumerate(open(BASE/'input'/'masks.jsonl')):
  yield i,json.loads(l)
def selection(a,minimum=7):
 P,Q,_,beta,w,typ,t,g,d1,d2,hmin,hmax,mask=a
 K=[i for i in range(630) if int(mask,16)>>i&1]
 cap=sum(rank(ts[0]+4*ts[1] for l,ts in map(KEYS.__getitem__,K) if l==L) for L in {KEYS[i][0] for i in K})
 if cap<minimum:return
 ff=[f for f in range(1,8) if not par(f&P) and not par(f&Q)]
 mu=[max(0,17+x-3*y)for x,y in zip(beta,w)]
 vv=[]
 for i in K:
  l,ts=KEYS[i];r=[]
  for c in range(3):
   x,y=TYPES[typ[c]];g=tn(P,x if ts[c]&1 else 0)^tn(Q,y if ts[c]&2 else 0)
   z=triple(g,l[c]);assert z is not None
   r.extend(tn(l[e],z)for e in range(3)if e!=c)
  vv.append(r)
 for sel in range(1<<len(K)):
  if sel.bit_count()<minimum or sel.bit_count()>17:continue
  ids=[j for j in range(len(K))if sel>>j&1]
  # local independent labels
  if sum(rank(KEYS[K[j]][1][0]+4*KEYS[K[j]][1][1] for j in ids if KEYS[K[j]][0]==L) for L in {KEYS[K[j]][0] for j in ids})!=len(ids):continue
  if any(not any(any(par(f&p)for p in KEYS[K[j]][0])for j in ids)for f in ff):continue
  if any(rank(vv[j][2*c+e] for j in ids)<mu[c]for c in range(3)for e in range(2)):continue
  yield tuple(K[j]for j in ids)
def main():
 C=collections.Counter();nsel=collections.Counter();local=collections.Counter()
 for i,a in masks():
  S=list(selection(a)); C['input']+=1
  if not S:C['none']+=1;continue
  C['model']+=1;nsel[len(S)]+=1
  for s in S:
   d=[]
   for c in range(3):
    pts={(a[0],1),(a[1],2)}|{(KEYS[j][0][c],KEYS[j][1][c])for j in s if KEYS[j][1][c]}
    d.append(sum(rank(t for p,t in pts if p==q)for q in range(1,8))-2)
   local[tuple(d)]+=1
 print(C,'selections',sum(k*v for k,v in nsel.items()),'permask',nsel,'relationdims',local)
if __name__=='__main__':main()
