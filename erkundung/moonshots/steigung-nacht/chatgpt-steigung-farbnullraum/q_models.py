from check import *
import json
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
def complete(file):
 J=json.load(open(file));m=J['m'];P=[tuple(x)for x in J['T']];B=[ten(a,b,2*m)for a,b in P];assert rank(B)==len(B)
 for i in range(3):
  for j in range(2):
   for k in range(m):
    a=1<<(2*i+j);b=1<<(j*m+k);z=ten(a,b,2*m)
    if Bcoords(B,z)is None:B.append(z);P.append((a,b))
 C=[0]*len(B)
 for i in range(3):
  for k in range(m):
   target=(1<<((2*i)*2*m+k))^(1<<((2*i+1)*2*m+m+k));h=Bcoords(B,target);assert h is not None
   for j in range(len(B)):
    if h>>j&1:C[j]^=1<<(i*m+k)
 T=[(a,b,c)for (a,b),c in zip(P,C)if c];assert all(C[i]for i in range(len(J['T']))) and brent(T,m) and rank(ten(a,b,2*m)for a,b,c in T)==len(T)
 CC=basis([sum(((c>>j)&1)<<i for i,(a,b,c)in enumerate(T))for j in range(3*m)]);assert all(Bcoords(CC,x) is not None for x in J['patt']);print(file,'width',m,'rank length',len(T),'Omega seed',len(J['T']),'patterns',rank(J['patt']))
 return T,m

def poly(T,m,maxdeg=6):
 r=len(T);C=basis([sum(((c>>j)&1)<<i for i,(a,b,c) in enumerate(T))for j in range(3*m)]);Cperp=null(C,r);P=[[sum(((a>>(2*j+c))&1)<<i for i,(a,b,z)in enumerate(T))for j in range(3)] for c in range(2)];A=[a&b for a in P[0]for b in Cperp];B=[a&b for a in P[1]for b in Cperp];O=sum(1<<j for j,(a,b,c)in enumerate(T)if cross(sum((a>>(2*i)&1)<<i for i in range(3)),sum((a>>(2*i+1)&1)<<i for i in range(3))));D=[];DY=[]
 for d in range(maxdeg+1):
  R=[(a<<(r*t)if t<=d else 0)|(b<<(r*(t-1)) if 0<t<=d+1 else 0)for a,b in zip(A,B)for t in range(d+2)];rr=rank(R);dims=(d+1)*r-rr;Y=[j for j in range(r)if not(O>>j&1)];dY=(d+1)*len(Y)-(rank(R+[1<<(i*r+j)for i in range(d+1)for j in range(r)if O>>j&1])-(d+1)*O.bit_count());D.append(dims);DY.append(dY)
 print('polynomial dims',D,'Y-only',DY,'difference',[a-b for a,b in zip(D,DY)])
 return D,DY
if __name__=='__main__':
 for f,d in [('q_seed13.json',None),('q_generic_seed13.json',1),('q_degree2_seed13.json',2),('q_degree3_seed13.json',3),('q_degree4_seed13.json',4)]:
  T,m=complete(f);D,DY=poly(T,m)
  if d:assert all(D[j]==DY[j]for j in range(d)) and D[d]>DY[d]
  # check F4 witness directly, for d>=2 evaluate polynomial at omega.
  J=json.load(open(f));r=len(T);h=0;z=[]
  if d:
   for w in J['ph']:
    a=0
    for i in range(d+1):
     if w>>i&1:a^=([1,2,3][i%3])
    z.append(a)
  else:z=J['ph']
  C=basis([sum(((c>>j)&1)<<i for i,(a,b,c) in enumerate(T))for j in range(3*m)]);P=[[sum(((a>>(2*j+c))&1)<<i for i,(a,b,z)in enumerate(T))for j in range(3)]for c in range(2)];alpha=[bits(p,r)^sc(bits(q,r),2)for p,q in zip(*P)];CC=gfbase([bits(c,r)for c in C]);w=en(z+[0]*(r-len(z)));assert w and all(not gf_red(prod(a,w),CC)for a in alpha);print('nonzero F4 q witness checked')
