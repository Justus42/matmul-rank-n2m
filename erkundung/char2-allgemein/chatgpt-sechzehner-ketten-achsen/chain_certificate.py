from base import *
def dot(a,b):return (a&b).bit_count()%2

def template(l):
 b=4*l+1
 E=[null([((1<<j)^sum(1<<(l+1+3*j+i)for i in range(3)if p>>i&1))for j in range(l)]+[((1<<(j+1))^sum(1<<(l+1+3*j+i)for i in range(3)if q>>i&1))for j in range(l)],b)for n,(p,q,r)in FR]
 return b,E

def cert(l,target):
 b,E=template(l);N=21*3*b;R=[];rhs=[]
 def form(P,c,a,x):return sum(x<<((((P-1)*3+c)*3+i)*b)for i in range(3)if a>>i&1)
 for (n,(p,q,r)),U in zip(FR,E):
  l0=next(a for a in range(1,8)if not dot(a,p)and dot(a,r));l1=next(a for a in range(1,8)if not dot(a,q)and dot(a,r))
  for x in U:
   R.append(form(p,0,n,x)^form(r,2,n,x));rhs.append(0)
   R.append(form(q,1,n,x)^form(r,2,n,x));rhs.append(0)
   R.append(form(p,0,l0,x)^form(q,1,l1,x)^form(r,2,l0^l1,x));rhs.append(dot(target,x))
 rr=rank(R);ra=rank(r|(v<<N) for r,v in zip(R,rhs));print('l',l,'b',b,'equations',len(R),'unknowns',N,'target',target,'rank',rr,ra)
 if rr!=ra:return False
 sol=next(x&((1<<N)-1)for x in null([r|(v<<N)for r,v in zip(R,rhs)],N+1)if x>>N&1)
 def g(P,c,x):return sum(dot((sol>>((((P-1)*3+c)*3+i)*b))&((1<<b)-1),x)<<i for i in range(3))
 count=0
 # Verify on EVERY state of each frame (for l3, 42*128=5376).
 for (n,(p,q,r)),U in zip(FR,E):
  for v in range(1<<len(U)):
   x=xor(u for j,u in enumerate(U)if v>>j&1);g0,g1,g2=g(p,0,x),g(q,1,x),g(r,2,x);assert dot(n,g0)==dot(n,g1)==dot(n,g2)
   a=g0^g2;bb=g1^g2;gam=next(gamma for gamma in (0,1)for alpha in (0,1)if a==(r if gamma else 0)^(p if alpha else 0));gam1=next(gamma for gamma in (0,1)for beta in (0,1)if bb==(r if gamma else 0)^(q if beta else 0));assert gam^gam1==dot(target,x);count+=1
 print('explicit lift verified states',count)
 return True
if __name__=='__main__':
 assert cert(3,6)
 assert not cert(2,6)
