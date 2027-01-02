from check import *
import math,glob
from model import rank as brank,basis,null,gfrank,mul
from collections import Counter
from functools import reduce
XOR=lambda a:reduce(int.__xor__,a,0)
def polynomial(p,q,mon):
 a=1
 for j in mon:a=(a if p>>j&1 else 0)^((a<<1)if q>>j&1 else 0)
 return a
def mons(d):return list(itertools.combinations_with_replacement(range(3),d))
def rows(O,w,D):
 mo=mons(D);A=[]
 for row in O:
  p,x=row[0];q,y=row[1];rr=[0]*(D+2)
  for i,V in enumerate(mo):
   c=polynomial(p,q,V)
   for j in range(D+1):
    if c>>j&1:rr[j]^=x<<(i*w);rr[j+1]^=y<<(i*w)
  A+=rr
 return A
def kern(O,w,D):return null(rows(O,w,D),w*len(mons(D)))
def times(v,D,j,w):
 mo=mons(D);mo2=mons(D+1);return sum((((v>>(i*w))&((1<<w)-1))<<(mo2.index(tuple(sorted(V+(j,))))*w))for i,V in enumerate(mo))
def ev(v,D,w,z): # GF64 evaluation over generic F8 or F64; output F64 packed basis
 vs=z;out=[0]*w
 for i,V in enumerate(mons(D)):
  c=1
  for j in V:c=mul(c,vs[j])
  for k in range(w):
   if v>>(i*w+k)&1:out[k]^=c
 return out

def data(f):
 J=json.load(open(f));return [tuple(sum((int(v)%2)<<j for j,v in enumerate(sum(t[k],[])))for k in ('u','v','w'))for t in J['products']],J['m']
def load(T,m):
 O=[];allD=[];allC=[[]for c in range(3)];WPs=[[]for p in range(8)]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1);row=[(p,x),(q,y),(p^q,x^y)];allD.extend(ten(p0,x0,m)for p0,x0 in row)
  for i,(p0,x0) in enumerate(row):allC[i].append(ten(p0,x0,m))
  if cross(p,q):
   O.append(row)
 W=basis(x for row in O for p,x in row);w=len(W);O=[[(p,Bcoords(W,x))for p,x in row]for row in O];return O,w

def prof(T,m,tag):
 assert brent(T,m);O,w=load(T,m);wp=[[]for i in range(8)]
 for row in O:
  for p,x in row:wp[p].append(x)
 K=[kern(O,w,d)for d in range(6)];g=[];evs=[]
 for d,kk in enumerate(K):
  g.append(len(kk)- (rank(times(v,d-1,j,w)for v in K[d-1]for j in range(3))if d else 0))
  evs.append([rank(sum(((x>>(i*w))&((1<<w)-1)) for i,V in enumerate(mons(d))if all(p>>j&1 for j in V)) for x in []) for p in []])
 print(tag,'o,w,L',len(O),w,3*len(O)-sum(rank(x)for x in wp),'K dims',list(map(len,K)),'gens',g)
 # Eval at generic point of extension F2^64 (1, a, a^2), full rank exact via gfrank
 print('generic evaluation ranks', [gfrank([ev(v,d,w,[1,2,4])for v in K[d]]) for d in range(1,5)])
 # binary point evaluation ranks (xor)
 print('point Wp dims', [rank(wp[p])for p in range(1,8)],'kernel eval', [[rank(XOR((v>>(i*w))&((1<<w)-1)for i,V in enumerate(mons(d))if all(p>>j&1 for j in V))for v in K[d])for p in range(1,8)] for d in range(1,5)])
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];prof(T,16,'79')
 for f in sorted(glob.glob('*gf2.json')):
  T,m=data(f);prof(T,m,f)
