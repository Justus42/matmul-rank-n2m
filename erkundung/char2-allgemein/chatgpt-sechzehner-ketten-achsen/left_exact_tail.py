from left_shrink import *
from common import coord

def exact_tail(rows,m):
 D,D0,U=vals(rows,m);o=len(rows);gap=3*m-len(U);N0=null(D0,3*m);L=[null([xor((x>>(j*m))&((1<<m)-1)for j in range(3)if P>>j&1)for x in N0],m)for P in range(1,8)];N1=null(U,3*m);assert len(N1)==gap
 assert gap<=2
 # all v yielding membership rank a>=3-gap. group by which pure directions intersect
 I=[]
 if gap==2:I=L
 elif gap==1:I=[fi(A,B)for A,B in combinations(L,2)]
 else:I=[fi(fi(L[0],L[1]),L[3])]
 # map each candidate subspace to the quotient projections mod D0 and U; gap <=2 so for each possible rank a, check exact. rank of membership in D0 can be tested after selecting basis candidates.
 V=set()
 for A in I:
  if len(A)<=16:V.update(xor(x for i,x in enumerate(A)if u>>i&1)for u in range(1,1<<len(A)))
  else:raise RuntimeError('large exact tail span')
 ret=[]
 for v in V:
  a=3-rank(red(ten(P,v,m),D0)for P in (1,2,4));b=3-rank(red(ten(P,v,m),U)for P in (1,2,4))
  if a==b:ret.append((a,v))
 return gap,ret,list(map(len,L)),list(map(lambda A:len(A),I))
if __name__=='__main__':
 import json
 for l in (1,2):
  J=json.loads(PTH.joinpath('left%d-shrunk.json'%l).read_text());m=J['m'];rows=J['rows'];o=len(rows)
  while True:
   gap,Q,L,I=exact_tail(rows,m);print('left',l,'m',m,'o',o,'gap',gap,'all possible next lines',Counter(a for a,v in Q),'pure spaces',L,'candidate maxdim',max(I,default=0),flush=True)
   if not Q:break
   a,v=max(Q);print("tail cut",l,m,v);rows=project(rows,m,v);m-=1
  PTH.joinpath('left%d-tail.json'%l).write_text(json.dumps({'m':m,'rows':rows}))
