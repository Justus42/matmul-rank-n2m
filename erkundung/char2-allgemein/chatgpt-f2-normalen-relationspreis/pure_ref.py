"""Independent direct local enumeration for the one-slot, pure-color-zero test.
No GL normalization, no lift() or bit-matrix rank routine from the main search.
"""
from functools import lru_cache
from itertools import product
from collections import Counter
P=tuple(range(1,8))
keys=tuple((p,q,t) for p in P for q in P if p!=q for t in (1,2,3))
def parity(a,b):return (a&b).bit_count()&1
def span(vs):
 out={0}
 for v in vs:
  if v not in out:out|={w^v for w in out}
 return out
def rank(vs):return len(span(vs)).bit_length()-1
def left(c,p):return (0,p) if c==0 else (p,0) if c==1 else (p,p)
def vals(p,q,x,y):
 return (p,q,p^q),(x,y,x^y)
def accum(t,u,P1,P2,c1,c2,d):
 # actual outer tensors as 3-bit columns, not contracted paths
 A,B=vals(*left(c1,P1),*u[:2]);C,E=vals(*left(c2,P2),*u[2:])
 return tuple(tuple((a if (t&1 and b>>i&1) else 0)^(c if (t&2 and e>>i&1) else 0) for i in range(d)) for a,b,c,e in zip(A,B,C,E))
@lru_cache(None)
def options(n,d,Z,P1,P2,c1,c2,slotc):
 has=not parity(n,Z)
 if not d:return () if has else ((None,tuple((i,0,15) for i in range(len(keys)))),)
 if d>parity(n,P1)+parity(n,P2):return ()
 vals0=range(1<<d);last=d-1
 # Use explicit enumeration in F2^d, with all four Y-rights, even at invisible points.
 out=set()
 for u in product(vals0,repeat=4):
  yz=tuple(a>>last for a in u) if has else None
  y1=parity(n,left(c1,P1)[1])*(u[0]^u[1])
  y2=parity(n,left(c2,P2)[1])*(u[2]^u[3])
  G=[None]+[accum(t,u,P1,P2,c1,c2,d) for t in (1,2,3)]
  rows=[]
  for i,(p,q,t) in enumerate(keys):
   er=set();req=0
   for x,y in product(vals0,repeat=2):
    okay=True
    for c,(l,v) in enumerate(zip((p,q,p^q),(x,y,x^y))):
     for b in range(d):
      z=(l if v>>b&1 else 0)^G[t][c][b]
      if has and b==last:
       if z and (c!=slotc or z!=Z):okay=False;break
      elif c==0:
       if z:okay=False;break
      elif parity(n,z):okay=False;break
     if not okay:break
    if not okay:continue
    ev=parity(n,q)*(x^y)^(y1 if t&1 else 0)^(y2 if t&2 else 0)
    er.add(ev)
    req |= 1<<((x>>last)|((y>>last)<<1)) if has else 15
   if er:
    assert len(er)==1
    rows.append((i,next(iter(er)),req))
  if rank(v for i,v,m in rows)==d:out.add((yz,tuple(rows)))
 return tuple(sorted(out))
def solve(d,Z,P1,P2,c1,c2,slotc,counts):
 groups=[]
 for n in P:
  if not d[n-1]:continue
  os=options(n,d[n-1],Z,P1,P2,c1,c2,slotc)
  if not os:return False
  groups.append((n,os))
 groups.sort(key=lambda t:len(t[1]))
 target=sum(d)-1
 def rec(i,D,common,off,slotmask):
  counts['nodes']+=1
  if len(D)<target:return False
  # all processed components must have full rank, except one relation on all 3 slot coordinates.
  has3=sum(not parity(n,Z) for n,_ in groups[:i])==3
  if rank(v for v,r in D.values())<off-int(has3):return False
  if i==len(groups):
   D={k:(v,r) for k,(v,r) in D.items() if not parity(v,slotmask)}
   return rank(v for v,r in D.values())>=target
  n,ops=groups[i];dd=d[n-1];has=not parity(n,Z)
  for b,rows in ops:
   if common is not None and b is not None and b!=common:continue
   new={k:(D[k][0]|(v<<off),D[k][1]&r) for k,v,r in rows if k in D and D[k][1]&r}
   if rec(i+1,new,b if common is None else common,off+dd,slotmask|((1<<(off+dd-1)) if has else 0)):return True
  return False
 return rec(0,{k:(0,15) for k in range(len(keys))},None,0,0)
def main():
 H=Counter();C=Counter()
 for a,b in [(1,1),(1,2)]:
  for Z in P:
   lo=[int(not parity(n,Z)) for n in P];hi=[parity(n,a)+parity(n,b) for n in P]
   for d in product(*(range(l,h+1) for l,h in zip(lo,hi))):
    if sum(d) not in (5,6):continue
    for c1,c2,slotc in product(range(3),repeat=3):
     H[sum(d),'all']+=1
     if solve(d,Z,a,b,c1,c2,slotc,C):H[sum(d),'pass']+=1
 print('independent pure',[(s,H[s,'all'],H[s,'pass'])for s in (5,6)],C)
if __name__=="__main__":main()
