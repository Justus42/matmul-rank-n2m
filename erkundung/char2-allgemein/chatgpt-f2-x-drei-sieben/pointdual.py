"""Simultaneous quotient by one/two rank-one wedge annihilator channels.
Pure slots and both Y references held fixed; full active cardinality and VP."""
from core import *
from collections import Counter,defaultdict
P=range(1,8)
FR=[(p,q)for p in P for q in P if p!=q]
def ytype(P,c):
 return ((0,P),(P,0),(P,P))[c]
def pairs(P,c,r):
 return (((P,0,r,r),(P,P,r,0)),((0,P,r,r),(P,P,0,r)),((P,0,0,r),(0,P,r,0)))[c]
def psi(p,q,x,y,d):return tensor(q,x^y,d)
def lcoeff(t,ys,d):
 return reduce(xor,(path(*y,d)for i,y in enumerate(ys)if t>>i&1),0)
def cube(qdim,P1,P2,pts,limit):
 d=qdim;mask=(1<<d)-1
 data={}
 for g in range(1,1<<(3*d)):
  if any(not (g>>(3*j)&7) for j in range(d)):continue
  pure=[];Ba=[];BE=[]
  for j,P0 in enumerate(pts):
   r=1<<j
   for c in range(3):
    if g>>(3*j+c)&1:
     pure.extend(pairs(P0,c,r));Ba.append(tensor(P0,r,d)<<(3*d*c));BE.append(tensor(P0,r,d))
  B=basis(Ba);E=basis(BE)
  for c2 in (0,1):
   p1,q1=ytype(P1,0);p2,q2=ytype(P2,c2)
   for x1,y1,x2,y2 in product(range(1<<d),repeat=4):
    ys=((p1,q1,x1,y1),(p2,q2,x2,y2))
    V=basis((*B,*(path(*y,d)for y in ys)))
    if len(V)!=len(B)+2:continue
    # n-normal quotient images: in Q2 each point channel is known and every
    # normal sees exactly those channels whose carrier is killed by n.
    ok=True
    for n in P:
     cut=sum(1<<j for j,T in enumerate(pts)if not dot(n,T));dd=cut.bit_count()
     if not dd:continue
     Y=[]
     for p,q,x,y in ys:
      Y.append((x&cut if dot(n,p)else 0)|((y&cut if dot(n,q)else 0)<<d)|(((x^y)&cut if dot(n,p^q)else 0)<<(2*d)))
     if rank(Y)<dd:ok=False;break
    if not ok:continue
    # Nonzero label per actual active. Each left frame has at most two,
    # and at most one for a prescribed label. Right values unique for P/Q slots.
    keys=[]
    for p,q in FR:
     for t in (1,2,3):
      k=lcoeff(t,ys,d);opts=[]
      for x,y in product(range(1<<d),repeat=2):
       if not rem(path(p,q,x,y,d)^k,B):
        e=psi(p,q,x,y,d)^reduce(xor,(psi(*Y,d)for i,Y in enumerate(ys)if t>>i&1),0)
        opts.append((p,q,x,y,t,e))
      if opts:
       assert len(opts)==1,opts
       keys+=opts
    cap=sum(min(2,sum((x[0],x[1])==(p,q)for x in keys))for p,q in FR)
    # Every active gives a nonzero label therefore actual count >=5.
    rQ=3*d+len(V);Rker=5*(14-d)
    need=2*rQ+Rker-69 # all raw relation copies vanish in point-channel quotient
    if cap<5:reason='cap'
    elif rank((*E,*(x[-1] for x in keys)))!=3*d:reason='target'
    elif 2*len(B)+2+min(limit,cap)<need:reason='VPcount'
    else:
     # Enumerate feasible subsets via all keys (usually at most 18).
     variants=defaultdict(list)
     for v in keys:variants[v[:2]].append(v)
     groups=list(variants.values());valid=[];wit=None
     # monotone pruning by target span plus maximum remaining support
     def rec(i,chosen):
      nonlocal wit
      if wit is not None:return
      if len(chosen)>limit:return
      if len(chosen)+sum(min(2,len(Vs))for Vs in groups[i:])<max(5,need-2*len(B)-2):return
      if len(chosen)>=5:
       R=basis(prodv(*v[:4],d)for v in [*pure,*ys,*chosen])
       if len(R)==rQ and all(not rem(tau(a,1<<j,d),R)for a in (1,2,4)for j in range(d)):
        fibres=defaultdict(list)
        for p,q,x,y in [*pure,*ys,*(z[:4] for z in chosen)]:fibres[p|(q<<3)].append(x|(y<<d))
        s=sum(rank(v)for v in fibres.values())
        if s>=need:wit=(len(chosen),s,rQ,chosen);return
      if i==len(groups)or len(chosen)==limit:return
      for j in range(min(2,len(groups[i]),limit-len(chosen)),-1,-1):
       for T in combinations(groups[i],j):rec(i+1,chosen+list(T))
     rec(0,[])
     reason='pass'if wit else 'VPsubset'
    data[g,c2,x1,y1,x2,y2]=(reason,cap,wit if reason=='pass'else None)
 H=Counter(r[0]for r in data.values());print('POINT',d,'limit',limit,'counts',sorted(H.items()),flush=True);print("CAP HIST",d,sorted(Counter(v[1]for v in data.values()).items()),flush=True)
 for k,v in sorted(data.items()):
  if v[0]=='pass':print('PASS',k,v,flush=True)
 return data
if __name__=='__main__':
 a=cube(2,1,2,(4,7),8)
 b=cube(1,1,2,(4,),12)
