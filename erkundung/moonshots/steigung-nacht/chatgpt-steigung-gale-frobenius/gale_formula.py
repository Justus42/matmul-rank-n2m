from check import *
from model import rank as brank,basis,null
from framebase import gadget
from colour_syzygy import red
import json,itertools
def profile(T,m,tag):
 assert brent(T,m);O=[];Dpath=[];allD=[];allC=[[]for c in range(3)];R=[];WPs=[[]for p in range(8)];WCs=[[[]for c in range(3)]for p in range(8)]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1)
  row=[(p,x),(q,y),(p^q,x^y)]
  allD.extend(ten(p0,x0,m)for p0,x0 in row);R.extend([x,y])
  for i,(p0,x0) in enumerate(row):allC[i].append(ten(p0,x0,m))
  if cross(p,q):
   O.append(row);Dpath.extend(ten(p0,x0,m)for p0,x0 in row)
   for c,(p0,x0) in enumerate(row):WPs[p0].append(x0);WCs[p0][c].append(x0)
 o=len(O);w=brank(x for P in O for p,x in P);b=2*o-w
 dp=brank(Dpath);d0=brank(allD);kap=2*m-d0
 xi=sum(map(brank,allC))-d0;theta=sum(map(brank,allC))-(len(T)-3*m)
 wp=sum(brank(WPs[p])for p in range(1,8));a=m-brank(v for p in range(1,8)for v in null(WPs[p],m));delta=wp-dp;ddc=sum(brank(WCs[p][c])for p in range(1,8)for c in range(3))-wp
 # generic class rank for Ω and V0
 mix=[ten(row[0][0],row[1][1],m)for row in O]
 sigO=o-(brank(Dpath+mix)-dp);sig1=o-(brank(allD+mix)-d0)
 # kernel module K_q: degree2 polynomial maps in w variables, vanishing on each Ω line
 # use X full but restrict W via basis and coordinates
 W=basis([x for P in O for p,x in P]);O=[[(p,Bcoords(W,x))for p,x in row]for row in O]
 # compute exact linear syzygies from Ω and all
 def syz(D,m):
  B=basis(D);cols=[sum(red(ten(cross(1<<i,1<<(j//m)),1<<(j%m),m),B)<<(3*m*i)for i in range(3))for j in range(3*m)]
  return len(Bker(cols)),6*m-3*len(B)+len(Bker(cols))
 e,n=syz(allD,m);assert n==3*kap+e
 d2=sy2_rows(O,w)
 L=3*o-wp;h1=3*o-dp;h2=4*o-(6*w-d2)
 # M_G= N_d/coker rank, K2 dimension d2; h2=4o−6w+d2
 tau=h2-L-a
 assert 0<=tau<=sigO,(tag,tau,sigO,h2,L,a)
 ep,np=syz([ten(p,x,w)for row in O for p,x in row],w)
 g2=d2-3*(3*w-dp)+np
 assert g2>=0
 assert e>=delta-a+sig1-tau,(tag,e,delta,a,sig1,tau)
 print(tag,'o,κ,e,δ,a,ξ,θ,σO,σ1,τ,g2,h1,h2,L',o,kap,e,delta,a,xi,theta,sigO,sig1,tau,g2,h1,h2,L)
def sy2_rows(O,w):
 # polynomial F(v) quadratic in v, substitute v=s p+t q then dot F(v), s x + t y
 P2=list(itertools.combinations_with_replacement(range(3),2));rows=[]
 for row in O:
  p,x=row[0];q,y=row[1];rr=[0]*4
  for i,(j,k) in enumerate(P2):
   c=[(p>>j&1)*(p>>k&1),((p>>j&1)*(q>>k&1))^((q>>j&1)*(p>>k&1)),(q>>j&1)*(q>>k&1)]
   for l,b in enumerate(c):
    if b:rr[l]^=x<<(i*w);rr[l+1]^=y<<(i*w)
  rows+=rr
 return 6*w-brank(rows)
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
 profile(T,16,'actual79');profile(gadget(T,16),16,'gadget86')
 TT,m=moving();profile(TT,m,'nonminimal121')
 from transpose_lift9 import build,M
 X=build(M,6);profile(X,6,'exotic46')
 T0=json.load(open('twist_counter.json'));profile(T0,8,'counter77')
