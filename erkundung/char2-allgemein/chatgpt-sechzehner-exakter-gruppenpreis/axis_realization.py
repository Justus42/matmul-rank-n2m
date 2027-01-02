from axis_operator import *
from common import aform,coord

def frame_spaces(Z,b,pi):
 Q=[0]+[xor(Z[j]for j in range(3)if P>>j&1)^diagmask((1<<b)-1,b)for P in range(1,8)]
 return [null([sum(((M>>(b*i+j))&1)<<i for i in range(b)) for M in [Q[P]^pi[c]for c,P in enumerate(fr)]for j in range(b)],b)for n,fr in FR]

def realization(E,b):
 frames=[(fr,f)for (n,fr),U in zip(FR,E)for f in U];o=len(frames)
 G=[xor((1,2,3)[c]<<(2*j)for j,(fr,f)in enumerate(frames)if fr[c]==P and f>>i&1)for P in range(1,8)for c in range(3)for i in range(b)];K=null(G,2*o);m=len(K)
 X=[sum(((x>>j)&1)<<i for i,x in enumerate(K))for j in range(2*o)]
 D=basis(ten(P,x,m)for j,(fr,f)in enumerate(frames)for P,x in zip(fr,[X[2*j],X[2*j+1],X[2*j]^X[2*j+1]]));cl=[red(ten(fr[0],X[2*j+1],m),D)for j,(fr,f)in enumerate(frames)]
 c=b-rank(xor(cl[j]for j,(fr,f)in enumerate(frames)if f>>i&1)for i in range(b));sigma=o-rank(cl)
 # group relation space, gap can increase beyond deliberate b
 G0=[sum((x<<(m*(3*(P-1)+c)))for c,(P,x)in enumerate(zip(fr,[X[2*j],X[2*j+1],X[2*j]^X[2*j+1]])))for j,(fr,f)in enumerate(frames)]
 ba=o-rank(G0)
 return c,sigma,ba,m,o,X,frames
if __name__=='__main__':
 b=3;pi=[diagmask(i,b)for i in (1,2,4)];I=diagmask(7,b)
 A=[Z for Z in range(512)if rank(sum([mker(Z^I^p,b)for p in pi],[]))==b];S=set(A);B=set()
 for x in A:
  for y in A:
   if x^y not in S:continue
   for z in A:
    if x^z not in S or y^z not in S or x^y^z not in S:continue
    B.add(canonical([x,y,z]))
 cnt=Counter();wit=None
 for Z0 in sorted(B):
  Z=tuple(Z0)+(0,)*(3-len(Z0));k=check(Z,b,pi);off=any(M&~I for M in Z)
  if k!=2:continue
  E=frame_spaces(Z,b,pi);c,sigma,ba,m,o,*_=realization(E,b);badNK=0
  for P in range(1,8):
   for col in range(3):
    F=[(n,x)for j,(n,fr)in enumerate(FR)if fr[col]==P for x in E[j]]
    r=rank(x for n,x in F);rr=rank(ten(n,x,b)for n,x in F)
    if rr<2*r:badNK+=1
  cnt[off,c,sigma,ba,badNK]+=1
  if off and c==0:wit=(Z,E,c,sigma,ba,m,o)
 print('realization counts',cnt,'survivor',wit)
