import os,sys,json,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from eta import *
from collections import Counter
@lru_cache(None)
def options(S,vis):
 # exact actual scalar tuple: native mask and 2 bits per active.
 groups=[{0}for _ in range(3)];B=[]
 for c,p in vis:
  groups[c]|={p^x for x in groups[c]}
  B+=list(pp(c,p))
 B=tuple(B);out=set()
 for r in range(64):
  nat=[r>>j&1 for j in range(6)]
  K=[];ok=True
  for k in S:
   pts,ts=KEYS[k];p,q,_=pts;V=[]
   for b in range(4):
    x,y=b&1,b>>1;v=(x,y,x^y)
    if all((pts[c]*v[c]^(nat[c] if ts[c]&1 else 0)^(2*nat[c+3] if ts[c]&2 else 0))in groups[c]for c in range(3)):
     V.append((b,pr(p,q,x,y)))
   if not V:ok=False;break
   K.append(V)
  if not ok:continue
  start=basis(B+pack(1,nat[:3])+pack(2,nat[3:]))
  if any(red(x*72,basis(start+tuple(z for V in K for b,z in V)))for x in (1,2,4)):continue
  def rec(i,A,m):
   if i==len(S):
    if all(not red(x*72,A)for x in (1,2,4)):out.add(m)
    return
   for b,z in K[i]:rec(i+1,basis(A+(z,)),m|(b<<(6+2*i)))
  rec(0,start,r)
 return frozenset(out)
def etatuple(a,r):
 C=tuple(coeff(a,(1,2,3),(0,0,0),c)for c in range(3));nat=[]
 for e,p in ((1,1),(2,2)):
  for c in range(3):
   q,K=solve(sv(C[c],e,5),[wd(p,x,5)for x in U])
   assert not any(eta(image(U,z)) for z in K)
   nat.append(eta(image(U,q)))
 v=sum(x<<i for i,x in enumerate(nat))
 for i,k in enumerate(r[3]):
  p,q,_=KEYS[k][0];z=three_twists(1,2,a[7],a[8],a[9],k,(1,2,3),(0,0,0),5)
  V={(eta(tn(p,nu,5)^z[0]),eta(tn(q,nu,5)^z[1]))for nu in range(32)if not red(tn(p,nu,5)^z[0],U)and not red(tn(q,nu,5)^z[1],U)}
  assert len(V)==1;x,y=V.pop();v|=(x|(y<<1))<<(6+2*i)
 return v
def joint(S,slots,words,tuples):
 d=len(words);base=[]
 def product(p,q,x,y):
  return tn(p,x,d)|(tn(p,y,d)<<(3*d))|(tn(q,x,d)<<(6*d))|(tn(q,y,d)<<(9*d))
 def pq(c,p,v):
  return [(product(p,0,v,v),product(p,p,v,0)),(product(0,p,v,v),product(p,p,0,v)),(product(p,0,0,v),product(0,p,v,0))][c]
 for j,k in enumerate(slots):
  v=sum(((w>>j)&1)<<i for i,w in enumerate(words))
  base.extend(pq(k//7,k%7+1,v))
 def bits(k):return sum(((u>>k)&1)<<i for i,u in enumerate(tuples))
 for i,k in enumerate(S):
  p,q,_=KEYS[k][0];base.append(product(p,q,bits(6+2*i),bits(7+2*i)))
 for j,p in enumerate((1,2)):
  x,y,z=[bits(3*j+c)for c in range(3)]
  base.extend((product(0,p,y^z,y),product(p,0,x,x^z),product(p,p,x,y)))
 B=basis(base)
 if len(B)<(6 if d==1 else 11 if d==2 else 5*d):return False
 for p in (1,2,4):
  for i in range(d):
   t=tn(p,1<<i,d)
   if red((t<<(3*d))|(t<<(6*d)),B):return False
 return True
def coherent(S,slots,d,e):
 s=len(slots);q=s-d
 if q<=0:return False
 if q>3:return True
 Opt={}
 for w in range(1,1<<s):
  vis=tuple(sorted({(k//7,k%7+1)for j,k in enumerate(slots)if w>>j&1}))
  Opt[w]=options(S,vis)
 for w in range(1,1<<s):
  if any(slots[j]%7!=3 for j in range(s)if w>>j&1):continue
  if e not in Opt[w]:continue
  if q==1 and joint(S,slots,(w,),(e,)):return True
  # all independent second supports and tuples consistent with eta.
  Q={}
  for v in range(1,1<<s):
   if v==w:continue
   z=tuple(t for t in Opt[v]if t^e in Opt[v^w])
   if z:Q[v]=z
  if q==2 and any(joint(S,slots,(w,v),(e,t))for v,L in Q.items()for t in L):return True
  if q==3:
   for v,L in Q.items():
    for u,M in Q.items():
     if u in (v,v^w):continue
     for a in L:
      if any(a^b in Opt[u^v]and a^b^e in Opt[u^v^w]and joint(S,slots,(w,v,u),(e,a,b))for b in M):return True
 return False
def main():
 ms=dict(map(json.loads,open(root/'input/in-old.jsonl')))
 rows=list(map(json.loads,open(root/'work/plane-rest.jsonl')))
 out=[];counts=Counter()
 for i,(idx,r,si,P,Us)in enumerate(rows):
  a=ms[idx];e=etatuple(a,r);Q=[]
  for g,t,d,pats in P:
   if pats[0]=='relaxed':Q.append((g,t,d,pats));continue
   ps=[p for p in pats if coherent(tuple(r[3]),tuple(p),d,e)]
   counts[(17-len(r[3]),len(pats),len(ps))]+=1
   if ps:Q.append((g,t,d,ps))
  print(i,idx,17-len(r[3]),'in',sum(len(p[3])if p[3][0]!='relaxed' else 1 for p in P),'out',sum(len(p[3])if p[3][0]!='relaxed' else 1 for p in Q),flush=True)
  if Q:out.append((idx,r,si,Q,Us))
 print('counts',sorted(counts.items()))
 with open(root/'work/joint-rest.jsonl','w')as f:
  for a in out:print(json.dumps(a,separators=(',',':')),file=f)
if __name__=='__main__':main()
