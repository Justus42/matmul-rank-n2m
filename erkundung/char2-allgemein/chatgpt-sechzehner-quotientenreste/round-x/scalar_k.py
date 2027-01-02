from line_cut import *
from exception_lines import aq
def scalar_prod(a,b):return sum(b<<(2*j)for j in range(6)if a>>j&1)
T0=canonical((1<<(4*i))^(2<<(4*i+2))for i in range(3))
def k_models():
 D={}
 for P in range(1,8):
  for u,v in combinations(range(1,4),2):
   a=sum(u<<(2*j)for j in range(3)if P>>j&1);d=sum(v<<(2*j)for j in range(3)if P>>j&1)
   bu=next(b for b in range(1,4)if (u&b).bit_count()%2==1 and not (v&b).bit_count()%2)
   bv=next(b for b in range(1,4)if (v&b).bit_count()%2==1 and not (u&b).bit_count()%2)
   K=canonical(list(T0)+[scalar_prod(a,bu)])
   assert rank(list(K)+[scalar_prod(d,bv)])==4
   D[K]=(P,u,v)
 return D
def pr(a,x):
 return xor(sum((x>>(2*i)&3)<<(2*j)for j in range(5)if aq(a,1<<i)>>j&1)for i in range(6))
def calc():
 D=k_models();H=Counter();w={}
 for K,L in combinations(D,2):
  assert len(fi(K,L))==3
  g=0;ids=[]
  for a in range(1,64):
   U=canonical(pr(a,x)for x in K);V=canonical(pr(a,x)for x in L)
   d=len(fi(U,V))-3
   g+=d
   if d:ids.append(a)
  H[g]+=1;w[g]=(D[K],D[L],ids)
 print('scalar p4 models',len(D),'pair saturation extras',sorted(H.items()),'witness',w)
if __name__=='__main__':calc()
