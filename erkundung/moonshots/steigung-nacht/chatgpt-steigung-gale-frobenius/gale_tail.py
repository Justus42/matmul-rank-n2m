from check import *
from model import rank as brank,basis,null
from framebase import gadget
import json,itertools
def polynomial(p,q,mon):
 a=1
 for j in mon:
  a=((a if p>>j&1 else 0)^((a<<1)if q>>j&1 else 0))
 return a
def e_rank(O,w,D):
 mon=list(itertools.combinations_with_replacement(range(3),D));rows=[]
 for row in O:
  p,x=row[0];q,y=row[1];rr=[0]*(D+2)
  for i,V in enumerate(mon):
   c=polynomial(p,q,V)
   for j in range(D+1):
    if c>>j&1:rr[j]^=x<<(i*w);rr[j+1]^=y<<(i*w)
  rows+=rr
 return brank(rows)
def use(T,m,tag):
 assert brent(T,m);O=[];Dpath=[];allD=[];allC=[[]for c in range(3)];WPs=[[]for p in range(8)];WCs=[[[]for c in range(3)]for p in range(8)]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1)
  row=[(p,x),(q,y),(p^q,x^y)];allD.extend(ten(p0,x0,m)for p0,x0 in row)
  for i,(p0,x0) in enumerate(row):allC[i].append(ten(p0,x0,m))
  if cross(p,q):
   O.append(row);Dpath.extend(ten(p0,x0,m)for p0,x0 in row)
   for c,(p0,x0) in enumerate(row):WPs[p0].append(x0);WCs[p0][c].append(x0)
 o=len(O);W=basis(x for row in O for p,x in row);w=len(W)
 dp=brank(Dpath);d0=brank(allD);xi=sum(map(brank,allC))-d0
 wp=sum(brank(WPs[p])for p in range(1,8));a=m-brank(v for p in range(1,8)for v in null(WPs[p],m));delta=wp-dp;ddc=sum(brank(WCs[p][c])for p in range(1,8)for c in range(3))-wp
 assert 3*ddc<=7*xi
 mix=[ten(row[0][0],row[1][1],m)for row in O]
 sigO=o-(brank(Dpath+mix)-dp);sig1=o-(brank(allD+mix)-d0)
 OO=[[(p,Bcoords(W,x))for p,x in row]for row in O]
 vals=[o*(D+2)-e_rank(OO,w,D)for D in range(6)]
 L=3*o-wp;assert vals[0]==2*o-w and vals[1]==3*o-dp
 assert L+a<=vals[2]<=L+a+sigO
 for D in range(3,6):assert L<=vals[D]<=L+(D-1)*sigO
 if sigO==0:assert vals[2:]==[L+a]+[L]*3
 print(tag,'Gale quotient Hilbert',vals,'L,common,σO,δcol overlap,ξ',L,a,sigO,ddc,xi)
T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
if __name__=='__main__':
 use(T,16,'actual79');use(gadget(T,16),16,'gadget86')
 TT,m=moving();use(TT,m,'nonminimal121')
 from transpose_lift9 import build,M
 X=build(M,6);use(X,6,'exotic46')
 T0=json.load(open('twist_counter.json'));use(T0,8,'counter77')
 # Actual direct sum of two genuine 79-blocks.
 def emb(t,m,M,off):
  a,b,c=t
  return a,sum(((b>>(i*m+j))&1)<<(i*M+j+off)for i in range(2)for j in range(m)),sum(((c>>(i*m+j))&1)<<(i*M+j+off)for i in range(3)for j in range(m))
 use([emb(t,16,32,z)for z in (0,16)for t in T],32,'direct sum 79+79')
