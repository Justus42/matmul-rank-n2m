import gf8 as F
from common import *
def realization(E,b):
 frames=[(fr,f)for (n,fr),U in zip(FR,E)for f in U];o=len(frames)
 G=[xor((1,2,3)[c]<<(2*j)for j,(fr,f)in enumerate(frames)if fr[c]==P and f>>i&1)for P in range(1,8)for c in range(3)for i in range(b)];K=null(G,2*o);m=len(K)
 X=[sum(((x>>j)&1)<<i for i,x in enumerate(K))for j in range(2*o)]
 D=basis(ten(P,x,m)for j,(fr,f)in enumerate(frames)for P,x in zip(fr,[X[2*j],X[2*j+1],X[2*j]^X[2*j+1]]));cl=[red(ten(fr[0],X[2*j+1],m),D)for j,(fr,f)in enumerate(frames)]
 c=b-rank(xor(cl[j]for j,(fr,f)in enumerate(frames)if f>>i&1)for i in range(b));sigma=o-rank(cl)
 G0=[sum((x<<(m*(3*(P-1)+c)))for c,(P,x)in enumerate(zip(fr,[X[2*j],X[2*j+1],X[2*j]^X[2*j+1]])))for j,(fr,f)in enumerate(frames)]
 ba=o-rank(G0)
 return c,sigma,ba,m,o,X,frames

def states(VS=None):
 b=12 if VS is None else 12*len(VS);E=[]
 for n,fr in FR:
  a,q,_=fr;M=[a,q,F.mul(a,a),F.mul(q,q)];active=list(range(4)) if VS is None else [4*i+j for i,(v,c)in enumerate(VS)if all((v&P).bit_count()%2==(cc!=c)for cc,P in enumerate(fr))for j in range(4)]
  E.append(null([sum(1<<j for j in range(b)if j//3 not in active)]+[sum((F.mul(M[i%4],1<<j)>>k&1)<<(3*i+j)for i in active for j in range(3))for k in range(3)],b) if False else null([1<<j for j in range(b)if j//3 not in active]+[sum((F.mul(M[i%4],1<<j)>>k&1)<<(3*i+j)for i in active for j in range(3))for k in range(3)],b))
 return E,b
if __name__=='__main__':
 for VS in (None,[(4,0),(2,1)],[(4,0),(2,1),(3,2)]):
  E,b=states(VS);print('starting',VS,b,sum(map(len,E)),rank(sum(E,[])),flush=True);c,sigma,ba,m,o,X,frames=realization(E,b);print('universal',VS,'c,sig,bactual,m,o',c,sigma,ba,m,o,flush=True)
  if c==sigma==0:
   print('independent class',VS,flush=True)
