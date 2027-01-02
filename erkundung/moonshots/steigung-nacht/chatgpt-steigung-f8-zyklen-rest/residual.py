from fano import *
from check import Bker,Blin
# phi: symmetric input basis e_i^2, e_i e_j+e_j e_i => V-out (3 bits)
def xx(P):
 return sum(((P>>i)&1)<<i for i in range(3))|sum((((P>>i)&1)*((P>>j)&1))<<(k+3) for k,(i,j) in enumerate([(0,1),(0,2),(1,2)]))
def sym(P,Q):return xx(P)^xx(Q)^xx(P^Q)
def func(s,r):return sum(r<<(3*j)for j in range(6)if s>>j&1)
def dot(a,b):return (a&b).bit_count()%2
def local(n):
 p,q,*_= [x for x in range(1,8)if not dot(x,n)]
 # impose phi(p^2), phi(q^2), phi(pq+qp) = p*a,q*b,p*b+q*a for scalar a,b
 C=[func(s,1<<i)for s in (xx(p),xx(q),sym(p,q))for i in range(3)]
 a=p|(q<<6);b=(q<<3)|(p<<6)
 U=[Blin(C,z)for z in Bker([((a>>j)&1) | (((b>>j)&1)<<1) for j in range(9)])]
 return basis(U)
U=[local(n)for n in range(1,8)]
print('local ranks',[len(u)for u in U],'global span',rank(sum(U,[])))
# normal conductor maps n -> sum n_i r_i in U_n, triple r_i in 18D.
cons=[]
for n,u in enumerate(U,1):
 ann=null(u,18)
 cons += [tensor(n,z,18)for z in ann]
K=null(basis(cons),54)
print('normal conductor dim',len(K),'slot span rank',rank((x>>(18*i))&((1<<18)-1)for x in K for i in range(3)))
idx=[3*j+i for j in range(6)for i in range(3)if not(j==i<3)]
F=[[sum((a>>j&1)<<i for i,j in enumerate(idx)) for a in b]for b in U]
K=[null(b,15)for b in F]
assert rank(tensor(n,w,15)for n,ws in enumerate(K,1)for w in ws)==45
print('negative: local line-integrability alone, abstract 15D coefficient space has full 45D normal span')
# Four off-point lines form K4, proper colors on any three imply fourth.
from itertools import product,combinations
for P in range(1,8):
 pts=[p for p in range(1,8)if p!=P];ns=[n for n in range(1,8)if dot(P,n)]
 hist=Counter()
 # all 3^6 assignments
 for c in product(range(3),repeat=6):
  col=dict(zip(pts,c));ok=sum(len({col[p]for p in pts if not dot(n,p)})==3 for n in ns)
  hist[ok]+=1
 assert hist[3]==0 and hist[4]==6
 # line-sum map of six point scalars has kernel linear restrictions.
 rows=[sum((not dot(n,p))<<j for j,p in enumerate(pts))for n in ns]
 L=null(rows,6)
 assert len(L)==3 and rank(L+[sum(dot(v,p)<<j for j,p in enumerate(pts))for v in range(1,8)])==3
 # off-point normals sum zero and rank 3: linear maps = even parity on four.
 assert rank(ns)==3 and ns[0]^ns[1]^ns[2]^ns[3]==0
print('7 missing-point K4 configurations; every 3-rainbow assignment is 4-rainbow, six total per point; line-sum kernel = linear')
