import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from equiv import *
from itertools import permutations
def parse_input(fn):
 L=iter(Path(fn).read_text().splitlines());K=None
 for l in L:
  a=l.split()
  if not a:continue
  if a[0]=='TYPE':
   th,ds,*K,n=a[1:];K=tuple(map(int,K));prof=tuple(tuple(map(int,next(L).split()))for _ in range(int(n)))
  elif a[0]=='MASK':
   _,i,th2,ds2,n,nr,nv,nk=a
   refs=tuple(tuple(map(int,next(L).split()))for _ in range(int(nr)))
   vv=tuple(map(int,next(L).split()));yk=tuple(map(int,next(L).split()))
   assert len(vv)==int(nv)
   keys=tuple(tuple(map(int,next(L).split()))for _ in range(int(nk)))
   yield (int(i),ds,K,prof,refs,yk,keys)
  else:raise ValueError(l)
GL=list(gl3()); assert len(GL)==168
def point_f(G,f):
 return next(a for a in range(8)if all(((a&G[p]).bit_count()^(f&p).bit_count())&1==0 for p in (1,2,4)))
def canon(z,perm,normalize=False,allinfo=False):
 ident,ds,K,prof,refs,yk,keys=z
 C=(0,*(next(j+1 for j,c in enumerate(perm)if c==a)for a in range(3)))
 # perm sends new color c to old color perm[c], C sends old epsilon to new epsilon.
 pp=tuple(sorted((p[0],p[1],*(a for c in perm for a in p[2+7*c:2+7*(c+1)]))for p in prof))
 pre=(tuple(K[c]for c in perm),pp) if allinfo else ()
 best=None
 for G in GL:
  r=tuple((a,*(G[v[c]]for c in perm))for a,*v in refs)
  y=tuple(point_f(G,yk[c])for c in perm)
  t=[]
  N=tuple(C[v&3]for v in range(4))
  for p,q,b,ir,*e in keys:
   ps=(p,q,p^q);p2,q2=G[ps[perm[0]]],G[ps[perm[1]]]
   ee=tuple(reduce(xor,(tensor(G[1<<a],N[(e[c]>>(2*a))&3],2)for a in range(3)),0)for c in perm)
   if normalize:ee=min(tuple(v^tensor(P,x,2)for P,v in zip((p2,q2,p2^q2),ee))for x in range(4))
   t.append((p2,q2,b,ir,*ee))
  v=(pre,r,y,tuple(sorted(t)))
  if best is None or v<best:best=v
 return best
if __name__=='__main__':
 Z={Path(f).stem[-3:]:list(parse_input(f))for f in sys.argv[1:]}
 for d in ('022','112'):
  H=defaultdict(list);Kprof={}
  for z in Z[d]:
   key=canon(z,(0,1,2));H[key].append(z[0]);f=z[2],tuple(sorted(z[3]));assert key not in Kprof or Kprof[key]==f;Kprof[key]=f
  print('orbits',d,sorted((v[0],len(v))for v in H.values()),flush=True)
 for d,Zs in Z.items():
  perms=[p for p in permutations(range(3))if ''.join(d[c]for c in p)==''.join(sorted(d))]
  H=Counter(min(canon(z,p,True,True)for p in perms)for z in Zs)
  if d==''.join(sorted(d)):ref=H;refs=globals().setdefault('refs',{});refs[d]=H
  else:assert H==refs[''.join(sorted(d))],d
  print('colour',d,len(Zs),len(H),'ok',flush=True)
