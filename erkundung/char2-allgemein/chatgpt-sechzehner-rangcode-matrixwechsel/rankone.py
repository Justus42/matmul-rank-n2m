from transfer import *
from random import Random
def circuit(weights):
 D={0:(0,0)}
 for a,w in enumerate(weights,1):
  F=D.copy()
  for k,(v,s)in D.items():
   j=k^a;h=(v+w,s|(1<<a))
   if j not in F or h[0]<F[j][0]:F[j]=h
  D=F
 return D[0]
def transforms(K,W,U,N):
 # linear map x in coefficients of W -> g_a(x,-) on coefficients of U
 Q=[]
 for a in N:
  B,C=K[a];BB=[coord(B,b)for b in W];CC=[coord(C,c)for c in U]
  Q.append([sum(((x&y).bit_count()%2)<<j for j,y in enumerate(CC))for x in BB])
 return Q
def nonzero_simultaneous(Q,w):
 # all odd subsets of maps on b must be nonzero: precisely the consistency of g_a(b,c)=1.
 # union-of-kernels by Mobius inclusion-exclusion on intersections, exact integers
 coeff={canonical([1<<j for j in range(w)]):1}
 N=len(Q)
 for z in range(1,1<<N):
  if z.bit_count()%2==0:continue
  rows=[xor(Q[j][i]for j in range(N)if z>>j&1)for i in range(w)]
  Z=canonical(fk(rows))
  for W,v in list(coeff.items()):
   if not v:continue
   H=fi(W,Z);coeff[H]=coeff.get(H,0)-v
  coeff={W:v for W,v in coeff.items()if v}
  if not coeff:return 0
 return sum(v*(1<<len(W))for W,v in coeff.items())
def exact(K):
 Bs=supp({a:B for a,(B,C)in K.items()});Cs=supp({a:C for a,(B,C)in K.items()})
 checks=0
 for W,S in Bs:
  for U,H in Cs:
   I=sorted(set(S)&set(H))
   for z in range(1,1<<len(I)):
    N=[a for j,a in enumerate(I)if z>>j&1]
    weights=[-1 if a in N else 0 if a in S or a in H else 1 for a in range(1,max(K)+1)]
    # negative possible only with at least one negative in a relation. Check parity syndrome.
    cost,s=circuit(weights)
    if cost>=0:continue
    checks+=1
    if nonzero_simultaneous(transforms(K,W,U,N),len(W)):
     return True,checks
 return False,checks
def brute(K,nb,nc):
 for b in range(1,1<<nb):
  for c in range(1,1<<nc):
   if circuit([localc(K,a,b,c)for a in range(1,max(K)+1)])[0]<0:return True
 return False
def small():
 rng=Random(76);hits=0
 for t in range(80):
  K={}
  for a in range(1,8):
   d=rng.randrange(3)
   while True:
    B=[rng.randrange(1,8)for j in range(d)];C=[rng.randrange(1,8)for j in range(d)]
    if rank(B)==rank(C)==d:break
   K[a]=B,C
  b=brute(K,3,3);q,_=exact(K);assert b==q;hits+=q
 print('rank-one exact vs exhaustive',80,hits,80-hits,flush=True)
 # paired rank formula vs direct matrix update for arbitrary matrices in char2
 for t in range(800):
  def mat(d):
   while True:
    B=[rng.randrange(1,32)for j in range(d)];C=[rng.randrange(1,32)for j in range(d)]
    if rank(B)==rank(C)==d:return B,C
  r,s=rng.randrange(6),rng.randrange(6);B,C=mat(r);U,H=mat(s)
  P=fk(B+U);Q=fk(C+H)
  z=rank([sum(((p&q).bit_count()%2)<<j for j,q in enumerate(Q))for p in P])
  direct=rank([xor(b for b,c in zip(B+U,C+H)if c>>i&1)for i in range(5)])
  assert direct==r+s-len(P)-len(Q)+z
 print('rank formula randomized exact',800,flush=True)
if __name__=='__main__':
 small()
 for tag in ('s0.json','k4-actual.json','left1-positive.json','left2-positive.json','mixed-mult.json'):
  m,T=load(tag);K=local(T);print(tag,'negative rank-one move',exact(K),flush=True)
