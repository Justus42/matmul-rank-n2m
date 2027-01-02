from check import *
from q_models import complete,poly
import json
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
def run(T,m,tag,maxdeg=5):
 assert brent(T,m);r=len(T);v=r-3*m;O=[]
 P=[[sum(((a>>(2*j+c))&1)<<i for i,(a,b,z)in enumerate(T))for j in range(3)] for c in range(2)]
 for i,(a,b,c) in enumerate(T):
  p=sum((a>>(2*j)&1)<<j for j in range(3));q=sum((a>>(2*j+1)&1)<<j for j in range(3));n=cross(p,q)
  if n:O.append((i,n,b))
 om=sum(1<<i for i,n,b in O);Y=[j for j in range(r)if not om>>j&1];C=basis([sum(((c>>j)&1)<<i for i,(a,b,c)in enumerate(T))for j in range(3*m)]);K=null(C,r);T_Y=basis(null(K+[1<<i for i,n,b in O],r));
 def red(x,B):
  for b in sorted(B,reverse=True):
   if x>>(b.bit_length()-1)&1:x^=b
  return x
 P_y=[sum(1<<j for j in Y if ((P[0][i]|P[1][i])>>j)&1)for i in range(3)];L=len(Bker([sum(red(p&z,T_Y)<<(r*i)for i,p in enumerate(P_y))for z in T_Y]));hY=len(T_Y)-L;ey=len(Y)-2*len(T_Y)
 R=[]
 for c in [2,3]:
  A=[bits(a,r)^sc(bits(b,r),c)for a,b in zip(*P)];rr=[prod(a,bits(b,r))for a in A for b in K];W=gfker([en(val(row,i)for row in rr)for i in range(r)]);Z=basis([]);Z=[proj(z,[i for i,n,b in O])for z in W];R.append(gfbase(Z))
 Z=[list(p.values())for p in R];qq=len(Z[0]);assert qq==len(Z[1]);zs=gf_rank(sum(Z,[]));tau=len(O)-rank(ten(n,b,2*m)for i,n,b in O);ub=len(O)-rank(b for i,n,b in O);assert 2*qq-zs<=ey+2*hY and tau>=zs and tau+2*(5*m-r)<=ub
 print(tag,'qF4',qq,'pair span/intersection',zs,2*qq-zs,'Y defect eY,hY',ey,hY,'tauN',tau,'UB',ub)
if __name__=='__main__':
 T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))];run(T,16,'actual79');
 for f in ['q_seed13.json','q_generic_seed13.json','q_degree2_seed13.json','q_degree3_seed13.json']:
  T,m=complete(f);run(T,m,f)
