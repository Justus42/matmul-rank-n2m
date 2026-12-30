"""Independent, one-slot certificate; no C++ tables or group-state search."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import basis,rank,rem,span,inter,null,tensor,dot,bits
from collections import Counter
from pathlib import Path
from itertools import product
from functools import reduce
from operator import xor

def read(f):
 it=iter(map(int,Path(f).read_text().split()))
 v=lambda n:tuple(next(it)for _ in range(n))
 i,ix,jx,k,n,nh,du,ng,ni,ne,nmu=v(11);b=v(3);g=v(3);chunks=v(nh);MP=v(7)
 F=[[[]for _ in range(7)]for _ in range(3)]
 for _ in range(ng):
  c,P,d=v(3);F[c][P-1].append(v(5))
 rel=v(5*nmu);I=[v(3)for _ in range(ni)];EC=[v(45)for _ in range(ne)];S=v(next(it))
 YY=[(v(2),v(15),v(15))for _ in range(2)]
 VV=[(v(3),v(15),v(15))for _ in range(ne)]
 td=v(3);mu=[];block=[]
 for c in range(3):
  mu.append([v(5)for _ in range(7)])
  block.append([[v(15)for _ in range(7)]for _ in range(ne)])
 J,E=v(2);gv=[v(1<<d)for d in chunks]
 assert next(it,None) is None
 return i,ix,jx,k,n,b,g,MP,F,I,EC,YY,VV,td,mu,block
def subspaces(vals):
 R={frozenset({0})}
 for x in sorted(vals-{0}):
  R|={s|frozenset(v^x for v in s)for s in R}
 return sorted((tuple(sorted(s))for s in R),key=lambda x:(len(x),x))
def proj(P,mu,x):
 return reduce(xor,(tensor(rem(1<<a,(P,)),rem((x>>(5*a))&31,(mu,) if mu else ()),5)for a in range(3)),0)
def solve_local(z,c,P,mut=False):
 i,ix,jx,k,n,b,g,MP,F,I,EC,YY,VV,td,mu,B=z
 j0=sum((p,q,p^q)[c]==0 for (p,q),_,_ in YY);slack=2*b[c]-3*g[c]+3*td[c]+j0-17
 vals={v for v in range(32)if MP[P-1]>>v&1}
 hist=Counter();opts=[]
 for H in subspaces(vals):
  H=set(H);hb=basis(H);d=len(hb)
  if d>b[c]:continue
  # The exact u-space where every prescribed slot generator lies in H.
  eq=[reduce(xor,(f[j]for j in range(5)if w>>j&1),0)for w in null(hb,5)for f in F[c][P-1]]
  a=mu[c][P-1];rels=H if any(a)else {0}
  for m in sorted(rels):
   if any(a)and not k and not m:continue
   L=basis((*eq,*(x^((m>>j)&1)for j,x in enumerate(a))))
   if 1 in L:hist['affine impossible']+=1;continue
   # Deliberately admit *all* inactives with this slot in H, no other slots checked.
   R=basis(proj(P,m,tensor((q,p,q)[c],v,5))for p,q,v in I if (p,q,p^q)[c]==P and v in H)
   syms=[]
   for block in B[c]:
    f=tuple(rem(v,L)for v in block[P-1])
    syms.append(sum(rem(proj(P,m,bits(v>>s&1 for v in f)),R)<<(15*s)for s in range(n+1)))
   # rank of symbolic functions bounds every evaluation rank; rank of union is another bound.
   rr=min(rank(syms),rank((v>>(15*s))&32767 for v in syms for s in range(n+1)))
   if mut:rr=len(B[c]) # remove the active rank price, not a valid equality
   loss=max(0,2*(d-bool(m))-len(R)-rr)
   hist['affine feasible']+=1;hist['loss',loss]+=1
   if loss<=slack:opts.append((tuple(sorted(H)),m,len(R),rr))
 return slack,hist,opts
if __name__=='__main__':
 old=[(f,int(u))for f,u in (l.split()for l in open('jobs.txt'))if int(f.split('_')[0])<83]
 H=Counter();M=Counter();W=[]
 for f,u in old:
  z=read('data/'+f);i=z[0];c=1 if i<67 else 2;P=5 if i in (51,58,67,74)else 6
  slack,h,opts=solve_local(z,c,P);assert not opts
  sm,hm,om=solve_local(z,c,P,True)
  assert slack==sm
  H[c,P,slack]+=1;M.update(h);W.append((f,len(om)))
  print(f,'slot',c,P,'slack',slack,'counts',sorted((str(k),v)for k,v in h.items()),'mutant',len(om))
 assert len(old)==64
 assert all(n for f,n in W)
 print('one-slot exclusions',sorted(H.items()),'total',sorted((str(k),v)for k,v in M.items()))
 print('mutant admits',sum(n>0 for f,n in W),'of',len(W))
