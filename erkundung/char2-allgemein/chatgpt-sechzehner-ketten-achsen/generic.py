from base import *
def dot(a,b):return (a&b).bit_count()%2
def pmul(a,b):return xor(a<<i for i in range(b.bit_length())if b>>i&1)
def frame_basis(n,p,q):
 u=next(i for i in range(1,8)if dot(p,i)and not dot(q,i));v=next(i for i in range(1,8)if dot(q,i)and not dot(p,i))
 return [[(n>>i)&1 for i in range(3)]+[0],[((u>>i)&1)*2^((v>>i)&1)for i in range(3)]+[1]]
def system(d,den=1):
 N=252*(d+1);R=[];rhs=[]
 def form(P,c,a,z):
  rows=[0]*(d+2);off=((P-1)*3+c)*12*(d+1)
  for j in range(3):
   if not a>>j&1:continue
   for i,v in enumerate(z):
    for k in range(d+1):
     for u in range(2):
      if v>>u&1:rows[u+k]^=1<<(off+(j*4+i)*(d+1)+k)
  return rows
 for n,(p,q,r)in FR:
  l=next(a for a in range(1,8)if not dot(a,p)and dot(a,r));l2=next(a for a in range(1,8)if not dot(a,q)and dot(a,r))
  for x in frame_basis(n,p,q):
   f0=form(p,0,n,x);f1=form(q,1,n,x);f2=form(r,2,n,x)
   for i in range(d+2):R+=[f0[i]^f2[i],f1[i]^f2[i]];rhs+=[0,0]
   f0=form(p,0,l,x);f1=form(q,1,l2,x);f2=form(r,2,l^l2,x)
   for i in range(d+2):R.append(f0[i]^f1[i]^f2[i]);rhs.append((pmul(den,x[3])>>i)&1)
 rr=rank(R);ra=rank(r|(v<<N) for r,v in zip(R,rhs));print(d,den,len(R),N,rr,ra)
 if rr!=ra:return None
 sol=next(v&((1<<N)-1)for v in null([r|(v<<N)for r,v in zip(R,rhs)],N+1)if v>>N&1)
 def g(P,c,z):
  A=[(sol>>(((P-1)*3+c)*12+i)*(d+1))&((1<<(d+1))-1)for i in range(12)]
  return [xor(pmul(A[j*4+i],z[i])for i in range(4))for j in range(3)]
 for n,(p,q,r)in FR:
  for x in frame_basis(n,p,q):
   a,b,c=g(p,0,x),g(q,1,x),g(r,2,x)
   H=lambda P,z:xor(z[i]for i in range(3)if P>>i&1)
   assert H(n,a)==H(n,b)==H(n,c)
   u=[v^w for v,w in zip(a,c)];v=[x^y for x,y in zip(b,c)]
   l=next(a for a in range(1,8)if not dot(a,p)and dot(a,r));l2=next(a for a in range(1,8)if not dot(a,q)and dot(a,r))
   assert H(l,u)^H(l2,v)==pmul(den,x[3])
 print('polynomial solution verified');return sol
if __name__=='__main__':
 assert system(2,6)!=None
 assert system(2,1)==None
