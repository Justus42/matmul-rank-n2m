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
