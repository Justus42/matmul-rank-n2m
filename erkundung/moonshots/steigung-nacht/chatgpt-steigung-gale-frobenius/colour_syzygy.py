from check import *
from model import rank as brank,basis,null
import json
from framebase import gadget
def red(x,B):
 for b in sorted(B,reverse=True):
  if x>>(b.bit_length()-1)&1:x^=b
 return x
def test(T,m,tag):
 assert brent(T,m);D=[[]for c in range(3)];O=[]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1)
  P=[(p,x),(q,y),(p^q,x^y)]
  for i,(p0,x0) in enumerate(P):D[i].append(ten(p0,x0,m))
  if cross(p,q):O.append(P)
 Ec=[]
 for D0 in D:
  B=basis(D0)
  cols=[sum(red(ten(cross(1<<i,1<<(j//m)),1<<(j%m),m),B)<<(3*m*i)for i in range(3))for j in range(3*m)]
  Ec.append(len(Bker(cols)))
 UB=Bker([v[0][1]|(v[1][1]<<m)for v in O]);b=len(UB)
 M=[]
 for u in UB:
  M.append([Blin([ten(P[c][0],P[c][1],m)for P in O],u)for c in range(3)])
 # lambda dimensions common full Pfad relation
 lam=b-brank(sum(x<<(3*m*c)for c,x in enumerate(v))for v in M)
 # polynomial syzygies of A(v) u(v)=0: coefficients of degree2 in V, 3 colours
 cols=[]
 for i in range(3):
  for v in M:
   out=0
   for c,x in enumerate(v):
    for j in range(3):
     k=sorted((i,j));idx=k[1]*(k[1]+1)//2+k[0]
     out^=((x>>(m*j))&((1<<m)-1))<<(m*(6*c+idx))
   cols.append(out)
 sl=len(Bker(cols));print(tag,'Ec',Ec,'UB,lambda,lin syz surplus',b,lam,sl-3*lam)
T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
test(T,16,'actual79');test(gadget(T,16),16,'gadget86')
TT,m=moving();test(TT,m,'nonminimal121')
from transpose_lift9 import build,M
X=build(M,6);test(X,6,'exotic46')
