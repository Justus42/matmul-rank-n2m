from field import *
from itertools import product
def can(V):
 P=F.base(V);K=sorted(P)
 for i,k in enumerate(K):
  for j in K[i+1:]:
   P[j]^=F.sc(P[k],F.val(P[j],k))
 return tuple(P[k]for k in K)
def intersect(A,B):
 Q=F.ker(list(A)+list(B));return can(F.lin(A,h)for h in Q)
def lat8(L):
 L=list(set(tuple(W)for W in L if W));Q=set(L);todo=L[:]
 while todo:
  A=todo.pop()
  for B in L:
   H=intersect(A,B)
   if H and H not in Q:Q.add(H);todo.append(H)
 return Q
def frame(B,m):
 D={}
 for i,x in enumerate(B):
  c=1<<i
  while x:
   k=x.bit_length()-1
   if k in D:y,v=D[k];x^=y;c^=v
   else:D[k]=x,c;break
  assert x
 def co(x):
  c=0
  while x:
   k=x.bit_length()-1
   y,v=D[k];x^=y;c^=v
  return c
 return co
def mode8(K,m,n,d,S):
 B=fieldbasis(S,m);co=frame(B,m);q=m//3
 D={a:can(sum(co(x)<<(m*i)for i,x in enumerate(pieces(v,m,n)))for v in V[d])for a,V in K.items()}
 assert all(len(V)*3==len(K[a][d])for a,V in D.items())
 W={}
 # all projectively normalized nonzero mode vectors
 for p in range(n):
  for rest in product(range(8),repeat=n-p-1):
   v=[0]*p+[1]+list(rest)
   for a,A in D.items():
    if not A:continue
    P=[[(x>>(m*i))&((1<<m)-1)for i in range(n)]for x in A]
    Z=[F.xor((x[i]^F.sc(x[p],v[i]))<<(m*i)for i in range(n)if i!=p)for x in P]
    U=F.ker(Z);G=can(F.lin([x[p]for x in P],u)for u in U)
    if G:W[a,F.en(v)]=G
 L=lat8(W.values())
 R=[]
 for U in L:
  J=[(a,v)for (a,v),V in W.items()if all(not F.red(x,F.base(V))for x in U)]
  r=sum(F.rank(v for b,v in J if a==b)for a in {a for a,v in J})
  R.append((r,U,J))
 print('GF8 width',q,'side',n,'mode spaces',len(W),'lattice',len(R),'ranks',sorted(Counter(r for r,U,J in R).items()),'max',max(r for r,U,J in R),flush=True)
 return R
if __name__=='__main__':
 m,T=load('mixed-mult.json');K=local(T);S=mult_structure(m,T);ST=tr(S,m)
 for n,d,V in ((2,0,S),(3,1,ST)):mode8(K,m,n,d,V)
