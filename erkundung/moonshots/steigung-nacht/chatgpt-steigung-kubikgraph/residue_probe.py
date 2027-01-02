from check import *
from q_models import complete
import framebase as F
T,m=complete('q_seed13.json');r=len(T);C=basis([sum(((c>>j)&1)<<i for i,(a,b,c) in enumerate(T))for j in range(3*m)]);K=null(C,r);P=[[sum(((a>>(2*j+c))&1)<<i for i,(a,b,z)in enumerate(T))for j in range(3)] for c in range(2)]
A=[p&b for p in P[0]for b in K];B=[p&b for p in P[1]for b in K];R=[F.bits(a,r)^F.sc(F.bits(b,r),F.rho)for a,b in zip(A,B)];w=r-F.rank(R);assert w==78
# generic rank at least this, Y-only rank78 from the fixed point-local paired target, so exact generic q=0.
O=[i for i,(a,b,c)in enumerate(T)if cross(sum((a>>(2*j)&1)<<j for j in range(3)),sum((a>>(2*j+1)&1)<<j for j in range(3)))];T_Y=null(K+[1<<i for i in O],r)
Y=[i for i in range(r)if i not in O];Yp=[sum(1<<j for j in Y if ((P[0][i]|P[1][i])>>j)&1)for i in range(3)]
def red(x,B):
 for b in sorted(B,reverse=True):
  if x>>(b.bit_length()-1)&1:x^=b
 return x
YY=basis(T_Y);L=len(Bker([sum(red(p&z,YY)<<(r*i)for i,p in enumerate(Yp))for z in YY]));assert L==w
# F4 W rank and residue ranks via binary W_c target intersections.
A4=[bits(p,r)^sc(bits(q,r),2)for p,q in zip(A,B)];w4=r-gf_rank(A4);assert w4==79
DD=[[],[],[]];PX=[];XR=[]
for a,b,c in T:
 p=sum((a>>(2*j)&1)<<j for j in range(3));q=sum((a>>(2*j+1)&1)<<j for j in range(3));x=b>>m;y=b&((1<<m)-1);row=[ten(p,x,m),ten(q,y,m),ten(p^q,x^y,m)];[DD[c].append(row[c])for c in range(3)];PX.append(p);XR.append(y)
M=[ten(p,y,m)for p,y in zip(PX,XR)];res=[]
for pp,dd in zip(P+[[p^q for p,q in zip(*P)]],DD):
 E=Bker([sum(red(a&z,C)<<(r*j)for j,a in enumerate(pp))for z in C]);Er=[Blin(M,Blin(C,z))for z in E];res.append(rank(Er+dd)-rank(Er))
assert res==[32,32,5];print('F8 rank W',w,'Y-only',L,'generic q=0; F4 W',w4,'h_F4',r-3*m-w4,'h_generic',r-3*m-w,'residues',res)
