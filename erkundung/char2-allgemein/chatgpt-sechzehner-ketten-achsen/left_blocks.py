from axis_realization import *
# single left singular block w0:K_dim=l -> H_dim=l+1, consecutive basis λ_j and w1 shifted.
def left_spaces(Z,l):
 b=l+1
 E=[]
 for n,(p,q,r)in FR:
  R=[]
  for j in range(l):
   R.append((1<<j)^xor(Z[3*j+i]for i in range(3)if p>>i&1));R.append((1<<(j+1))^xor(Z[3*j+i]for i in range(3)if q>>i&1))
  E.append(null(R,b))
 return E

def pair_check(E,b):
 S=[basis(x for j,(n,fr)in enumerate(FR)if n==N for x in E[j])for N in range(1,8)]
 return all(rank(S[i]+S[j])==b for i,j in combinations(range(7),2))

def nk_check(E,b):
 for P in range(1,8):
  for c in range(3):
   F=[(n,x)for j,(n,fr)in enumerate(FR)if fr[c]==P for x in E[j]]
   if rank(ten(n,x,b)for n,x in F)!=2*rank(x for n,x in F):return False
 return True
if __name__=='__main__':
 import random
 R=random.Random(741)
 for l in (1,2,3):
  b=l+1;Xs=product(range(1<<b),repeat=3*l)if l==1 else (tuple(R.randrange(1<<b)for i in range(3*l))for j in range(20000 if l==2 else 5000))
  cnt=Counter();wit=None
  for Z in Xs:
   E=left_spaces(Z,l)
   if not pair_check(E,b):continue
   cnt['pair']+=1
   if not nk_check(E,b):continue
   cnt['NK']+=1
   c,sigma,ba,m,o,*_=realization(E,b);cnt['c='+str(c)]+=1
   if c==0:
    # all compatible coefficient maps, not just prescribed chain
    rel=[ten(p,f,b)^(f<<(3*b)) for (n,(p,q,r)),U in zip(FR,E)for f in U]+[ten(q,f,b)^(f<<(4*b))for (n,(p,q,r)),U in zip(FR,E)for f in U]
    dim=5*b-rank(rel);cnt['Kdim='+str(dim)]+=1
   if c==0 and dim==l and wit is None:wit=(Z,sigma,ba,m,o,E)
  print('left block',l,cnt,'survivor',wit,flush=True)
