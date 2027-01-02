from check import *
l,b,n,Q,M=functions(A)
a1=list(gfbase(prod(nn,ll)for nn in n for ll in l).values());assert len(a1)==8
F=Q+M
# Dual rows to F using columns.
Ann=gfker([en([val(f,j)for f in F])for j in range(42)])
assert len(Ann)==27
# For each dual row, compute products with each of 8 a1 functions.
AP=[[prod(f,g)for f in a1]for g in Ann]
C=Counter();best=None;count=0
for i in range(8):
 for rem in range(4**i):
  c=(1<<(2*i))|rem
  # Rows basis of hyperplane c^perp: e_j + c_j e_i
  cons=[g[j]^sc(g[i],val(c,j))for g in AP for j in range(8)if j!=i]
  piv=gfbase(cons);d=42-len(piv);C[d]+=1
  if d:
   # kernel can be computed by checking each coordinate's e_j against row span
   active=[j for j in range(42)if gf_red(1<<(2*j),piv)]
   if len(active)==42:
    best=c,d;break
  count+=1
 if best:break
print('count',count,'conductor dims',C,'nonzero everywhere',best)
