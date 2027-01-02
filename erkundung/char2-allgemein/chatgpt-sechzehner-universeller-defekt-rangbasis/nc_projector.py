from projector import *
from itertools import product
# finite noncommutative correspondence polynomial, degree <=2; variable 1..14; monomial () constant
WORDS=[()]+[(i,)for i in range(14)]+list(product(range(14),repeat=2));idx={w:i for i,w in enumerate(WORDS)}
def coeff_pol(A,c):
 return [(A[0],())]+[(A[j+1],(k,))for j in range(7)for k in ([j]if c==0 else [j+7]if c==1 else [j,j+7])]
def prodpol(X,Y,d):
 pol={}
 for a,u in X:
  for b,v in Y:
   w=u+v;pol[w]=pol.get(w,0)^mult(a,b,d)
 return pol

def addpol(P,Q):
 for w,x in Q.items():P[w]=P.get(w,0)^x
 return P

def entries(P,d):return [sum(1<<idx[w]for w,x in P.items()if x>>i&1)for i in range(d*d)]

def constraints(d,A,B,X,stage=3):
 R=[];T=[coeff_pol(A,c)for c in range(3)]
 # global orthogonal idempotents
 for c,e in product(range(3),repeat=2):R+=entries(addpol(prodpol(T[c],T[e],d),dict((w,a)for a,w in T[c])if c==e else {}),d)
 print('global',rank(R),'zero',not red(1,basis(R)),flush=True)
 if stage==1:return basis(R)
 for n in range(1,8):
  ps=[P for P in range(1,8)if not(n&P).bit_count()%2];r=len(B[n,ps[0]])
  for c in range(3):
   G=[coeff_pol(X[n,P],c)for P in ps]
   for i,j in product(range(3),repeat=2):R+=entries(addpol(prodpol(G[i],G[j],r),dict((w,a)for a,w in G[i])if i==j else {}),r)
 print('local',rank(R),'zero',not red(1,basis(R)),flush=True)
 if stage==2:return basis(R)
 for n in range(1,8):
  ps=[P for P in range(1,8)if not(n&P).bit_count()%2];r=len(B[n,ps[0]])
  G=[coeff_pol(X[n,P],c)for P in ps for c in range(3)]
  for i,j in combinations(range(9),2):R+=entries(addpol(prodpol(G[i],G[j],r),prodpol(G[j],G[i],r)),r)
 print('commuting',rank(R),'zero',not red(1,basis(R)),flush=True)
 return basis(R)
if __name__=='__main__':
 m,T=load('k4-actual.json');d,A,B,X=coeff(T,m)
 R=constraints(d,A,B,X);print('noncomm rel rank',len(R),'affine surviving',len(WORDS)-len(R));
