"""Keil labels n=2, F-independent and one F-relation,
single point channel in T; test first before enumerating DK cores."""
from pointmask import *
from functools import lru_cache
def cross(a,b):
 return (((a>>1&1)*(b>>2&1)^(a>>2&1)*(b>>1&1)) | (((a>>2&1)*(b&1)^(a&1)*(b>>2&1))<<1) | (((a&1)*(b>>1&1)^(a>>1&1)*(b&1))<<2))
P=4 # anchors 1,2, independent with P
def normslots(P):return tuple(n for n in range(8)if not dot(n,P))
# G coeff matrices w=(low3,high3) of normals; ensure binary coefficient rank2
def support(w):return [((w>>i)&1)|(((w>>(i+3))&1)<<1)for i in range(3)]
def ecols(typ):
 if typ==0:  # F-independent: eps0γ1,eps0γ2 ; eps1γ1,eps1γ2
  return ((1,2),(4,8),(5,10))
 # relation eps0γ1=eps1γ2, third basis eps1γ1
 return ((1,2),(4,1),(5,3))
def scale(W,eps,c):
 return tensor(W&7,eps[0],c)^tensor(W>>3,eps[1],c)
def contr(W,z,eps):
 return ((W&7)if dot(z,eps[0])else 0)^((W>>3)if dot(z,eps[1])else 0)
@lru_cache(None)
def assemble(p,q,W0,W1):
 N=[]
 for i in range(2):
  a,b=(W0>>(3*i))&7,(W1>>(3*i))&7
  v=[x for x in range(8)if cross(p,x)==a and cross(q,x)==b]
  if not v:return None
  assert len(v)==1
  N.append(v[0])
 return N[0]|(N[1]<<3)
def masks_for(typ,w1,w2,c2,z):
 e=ecols(typ);Y=[]
 for i,P0,w,c in ((0,1,w1,0),(1,2,w2,c2)):
  vals={}
  for j in range(3):
   if j==c:continue
   v=contr(w,z,e[j]);a=cross(P0,P)
   if v not in (0,a):return None
   vals[j]=int(v==a)
  # recover x/y from visible values, invisible = sum of other two
  vals[c]=reduce(xor,vals.values(),0)
  t=vals[0]|(vals[1]<<1)
  if t==0:return None
  Y.append(t)
 K=[]
 for p,q in FR:
  for t in (1,2,3):
   w=[((0 if j==0 else w1)if t&1 else 0)^((0 if j==c2 else w2)if t&2 else 0)for j in range(3)]
   N=assemble(p,q,w[0],w[1])
   if N is None:continue
   assert contr(w[2],0,(0,0))==0 # harmless identity; third weighted equality follows summation
   if cross(p^q,N&7)!=(w[2]&7)or cross(p^q,N>>3)!=(w[2]>>3):continue
   x,y=contr(N,z,e[0]),contr(N,z,e[1])
   for v in (0,1):
    xx=x^(p if v else 0);yy=y^(q if v else 0)
    if xx in (0,P)and yy in (0,P):K.append((p,q,t))
 assert len(K)==len(set(K))
 # independent purely scalar maximal-mask condition
 assert set(K)<=masks(P,c2,*Y)
 return tuple(Y),K
if __name__=='__main__':
 H=Counter();wit={}
 for typ in (0,1):
  d=4 if typ==0 else 3
  for a,b,c,f in product(normslots(1),normslots(1),normslots(2),normslots(2)):
   w1=a|(b<<3);w2=c|(f<<3)
   if not w1 or not w2 or rank(support(w1)+support(w2))!=2:continue
   for c2,z in product(range(2),range(1,1<<d)):
    R=masks_for(typ,w1,w2,c2,z)
    if R is None:continue
    Y,K=R;cap0=cap(K);H[typ,c2,cap0]+=1
    if cap0>=5:
     wit.setdefault((typ,c2,cap0),(w1,w2,z,Y,K))
 print('n=2 point masks',sorted(H.items()))
 for k,v in sorted(wit.items()):print('STILL',k,v)
