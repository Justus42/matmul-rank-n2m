from hyperplane import *
def construct(m,D,Ts):
 P=points(D,m);V=[1,2,3];A=[]
 for row in Ts:
  (p,x),(q,y),(z,w)=row;assert p^q==z and x^y==w
  aa=sum(((p>>i)&1)<<(2*i)|((q>>i)&1)<<(2*i+1)for i in range(3));bb=y|(x<<m);A.append((aa,bb))
 for c in range(3):
  DC=[];DD=[]
  for p in range(1,8):
   for b in P[p,c]:
    v=ten(p,b,m)
    if rank(DD+[v])>len(DD):DD.append(v);DC.append((p,b))
  assert rank(DD)==len(D[c])==rank(D[c]+DD)
  for d in range(3):
   if d==c:continue
   l=next(v for v in V if (v&V[d]).bit_count()%2==0)
   c2=3-c-d;rr=next(v for v in V if ((v&((V[c]&1)<<1|V[c]>>1)).bit_count()%2)==1 and ((v&((V[c2]&1)<<1|V[c2]>>1)).bit_count()%2)==0)
   for p,b in DC:
    aa=sum(((p>>i)&1)*((l>>j)&1)<<(2*i+j)for i in range(3)for j in range(2));bb=(b if rr&1 else 0)|((b if rr&2 else 0)<<m);A.append((aa,bb))
 cols=[];pairs=[]
 for a,b in A:
  col=ten(a,b,2*m)
  if rank(cols+[col])>len(cols):cols.append(col);pairs.append((a,b))
 tar=[ten(1<<(2*i),1<<j,2*m)^ten(1<<(2*i+1),1<<(m+j),2*m)for i in range(3)for j in range(m)]
 C=[0]*len(cols)
 for i,t in enumerate(tar):
  h=Bcoords(cols,t);assert h is not None
  for j in range(len(cols)):
   if h>>j&1:C[j]|=1<<i
 T=[(a,b,c)for (a,b),c in zip(pairs,C)if c];assert brent(T,m)
 print('REAL CONSTRUCT',m,len(T), 'claimed cost',3*m+sum(map(len,D)),'saving',5*m-len(T),'rate',len(T)/m,flush=True)
 assert len(T)<=3*m+sum(map(len,D))
 return T
if __name__=='__main__':
 import sys,os
 f=sys.argv[1];J=json.load(open(f));T=construct(J['m'],J['D'],J['terms']);json.dump({'m':J['m'],'terms':T},open(f+'.actual.json','w'))
