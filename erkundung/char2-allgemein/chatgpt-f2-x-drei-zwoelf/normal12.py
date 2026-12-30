"""One fixed normal certificate for each old budget row, no parameter enumeration."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from audit12 import *
H=Counter()
for f,u in (l.split()for l in open('jobs.txt')):
 z=read('data/'+f);i,ix,jx,k,n,b,g,MP,F,I,EC,YY,VV,td,mu,B=z
 if not k:continue
 c=1 if i<67 else 2;P=5 if i in (51,58,67,74)else 6
 slack=2*b[c]-3*g[c]+3*td[c]+sum((p,q,p^q)[c]==0 for (p,q),_,_ in YY)-17
 assert slack==0 and not any(mu[c][P-1])
 # The *entire* possible inactive image, all possible active values,
 # and the P-axis (to make normal act on the quotient).
 A=[tensor(P,v,5)for v in (1,2,4,8,16)]
 A += [tensor((q,p,q)[c],v,5)for p,q,v in I if (p,q,p^q)[c]==P]
 A += [bits(x>>j&1 for x in v[P-1])for v in B[c]for j in range(n+1)]
 N=null(A,15);found=[]
 for a in sorted(span(N)-{0}):
  vals=[reduce(xor,(f[j]for j in range(5)if dot(a,tensor(q,1<<j,5))),0)for q in range(1,8)for f in F[c][P-1]]
  # A nonzero constant combination of the tests proves the normal is not
  # zero on A/P tensor H, at *every* common parameter point.
  if 1 in basis(vals):found.append((a,vals))
 assert found,(f,N)
 a,vals=found[0];assert all(not dot(a,v)for v in A)
 # a witness subset of the evaluation equations summing to constant one
 # Usually this is a single equation.
 hit=next(((q,j)for q in range(1,8)for j,v in enumerate(F[c][P-1])if vals[(q-1)*len(F[c][P-1])+j]==1),None)
 print(f,'slot',c,P,'normal',a,'rank-ann',len(N),'direct',hit)
 H[c,P,a]+=1
print('uniform one-normal closures',sum(H.values()),sorted(H.items()))
