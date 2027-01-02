from check import *
l,b,n,Q,M=functions(A)
a1=list(gfbase(prod(nn,ll)for nn in n for ll in l).values());assert len(a1)==8
F=Q+M
def proj_support(rows,S):return gf_rank(proj(x,S)for x in rows)
C=Counter();worst=None
for i in range(8):
 for rem in range(4**i):
  c=(1<<(2*i))|rem
  f=gflin(a1,c);S=[i for i in range(42)if val(f,i)==0]
  q=proj_support(F,S);C[q]+=1
  if q>=15:worst=(c,S,q);break
 if worst:break
print(C,'worst',worst)
