"""One-dimensional projected right-space test, simultaneous active keys, pure colour groups and Y references."""
from model import *
def check(t,d,c,p,r,L,T,U,z):
 def pr(x):return sum(dot((x>>(d*a))&((1<<d)-1),z)<<a for a in range(3))
 B=basis(pr(x)for x in U)
 if len(B)!=1:return None
 P=B[0]
 def val(x):
  y=pr(x);assert y in (0,P);return int(bool(y))
 keys0=defaultdict(set);Y=defaultdict(set)
 for a,b,x,y,l in T:
  if l:
   v=(a,b,val(x),val(y))
   if a and b and a!=b:keys0[a,b,l].add(v)
   else:Y[l].add(v)
 assert all(len(v)==1 for v in keys0.values()),keys0
 assert all(len(v)==1 for v in Y.values()),Y
 ys=[next(iter(Y[i]))for i in (1,2)]
 pure=(((P,0,1,1),(P,P,1,0)),((0,P,1,1),(P,P,0,1)),((P,0,0,1),(0,P,1,0)))
 ks=sorted(keys0)
 # Per left frame at most two actual active keys. A projected kernel pure class may be zero;
 # at a point cut all inactive Omega project to zero.
 hist=Counter();wit={}
 for g in range(1,8):
  base=[v for i in range(3)if g>>i&1 for v in pure[i]]+ys
  for s in range(5,min(12,len(ks))+1):
   for inds in combinations(range(len(ks)),s):
    K=[ks[i]for i in inds]
    if max(Counter(k[:2]for k in K).values(),default=0)>2:continue
    V=base+[next(iter(keys0[k]))for k in K]
    R=basis(prodv(a,b,x,y,1)for a,b,x,y in V)
    if any(rem(tau(a,1,1),R)for a in (1,2,4)):continue
    ff=defaultdict(list)
    for a,b,x,y in V:ff[a|(b<<3)].append(x|(y<<1))
    sQ=sum(rank(v)for v in ff.values());rQ=len(R)
    # IH for kernel of width 13; chi=0 since all full point-relation coefficients killed.
    if sQ<2*rQ-4:continue
    hist[s,g.bit_count()]+=1;wit.setdefault((s,g.bit_count()),(g,K,rQ,sQ))
 return z,P,sorted(hist.items()),wit
if __name__=='__main__':
 for l in open('pointbudget.txt'):
  if not l.startswith('KEEP'):continue
  a=l.split();t,d,c,p,r=map(int,a[1:6]);L=tuple(map(int,a[6:a.index('S')]))
  v,_=local(t,d,L,c,p,r);T,U,*_=v
  forms=basis((z>>(d*a))&((1<<d)-1)for z in L for a in range(3))
  for z in sorted(span(forms)-{0}):
   q=check(t,d,c,p,r,L,T,U,z)
   if q:print(t,d,c,p,r,*L,'cut',q,flush=True)
