from check import *
l,b,n,Q,M=functions(A)
a1=list(gfbase(prod(nn,ll)for nn in n for ll in l).values());assert len(a1)==8
F=Q+M
Ann=gfker([en([val(f,j)for f in F])for j in range(42)])
AP=[[prod(f,g)for f in a1]for g in Ann]
C=Counter();best=None;seen=0
for i in range(8):
 for rem in range(4**i):
  c=(1<<(2*i))|rem
  cons=[g[j]^sc(g[i],val(c,j))for g in AP for j in range(8)if j!=i]
  piv=gfbase(cons);d=42-len(piv)
  if not d:continue
  # annihilator of row constraints, use transposed kernel
  P0=[a1[j]^sc(a1[i],val(c,j))for j in range(8)if j!=i]
  rcons=list(piv.values())
  G=gfker([en([val(z,j)for z in rcons])for j in range(42)])
  assert len(G)==d
  # all possible combinations over GF4.
  rk=Counter()
  for a in range(1,4**d):
   f=gflin(G,a)
   H=[prod(f,g)for g in P0]
   assert gf_rank(F+H)==15
   rk[gf_rank(H)]+=1
   if gf_rank(H)==7:
    best=(c,f,G,P0);break
  print('hyperplane',hex(c),'conductor dimension',d,'rank distribution',sorted(rk.items()),flush=True)
  C[max(rk)]+=1;seen+=1
  if best:break
 if best:break
print('count nonzero',seen,'max rank',C,'best',tuple(hex(x)if isinstance(x,int)else [hex(y)for y in x]for x in best)if best else None,flush=True)
