from residual_class import *
def theta(PH):
 A=[PH[5],PH[4],PH[3]]
 return sum(((A[i]>>i)&1)<<i for i in range(3))|sum((((A[i]>>j)^(A[j]>>i))&1)<<(k+3)for k,(i,j)in enumerate([(0,1),(0,2),(1,2)]))
assert theta(PH[0])==0
T=[theta(PH[i])for i in range(1,22)]
J=[basis(T[3*i:3*i+3])for i in range(7)]
assert rank(T)==6 and all(len(j)==2 for j in J) and all(rank(x+y)==4 for i,x in enumerate(J)for y in J[:i])
assert all(Blin(T[3*(p-1):3*p],p)==0 for p in range(1,8))
print('seven exceptional theta planes: dimension2 each, pairwise disjoint; theta kernel v parallel P')
def al(i,n):
 if i<4:return (1 if i==0 else n>>(i-1)&1)
 P=(i-4)//3+1;j=(i-4)%3
 return (dot(n,P)<<(1+3*(P-1)+j))
alpha=[[al(i,n)for n in range(1,8)]for i in range(25)]
def defect(x,n):
 return (x&1)^sum((n>>j&1)*(x>>(1+3*(P-1)+j)&1)for P in range(1,8)for j in range(3))%2
K=Bker([sum(defect(x,n)<<(n-1)for n,x in enumerate(a,1))for a in alpha])
assert len(K)==18 and all(not k&1 for k in K)
E=[]
for i in range(25):
 z=0
 for n,x in enumerate(alpha[i],1):
  p,q,*_=[p for p in range(1,8)if not dot(p,n)]
  z^=cls(n,p,q,x)
 E.append(z)
TH=[0]*4+T
R=[Blin(TH,k)for k in K];C=[Blin(E,k)for k in K]
assert rank(R)==rank(C)==rank([x|(y<<6)for x,y in zip(R,C)])==3
assert all(x<8 for x in R)
print('formal normal relations: theta sum lies in diagonal 3-space and is linearly equivalent to summed residual class')
