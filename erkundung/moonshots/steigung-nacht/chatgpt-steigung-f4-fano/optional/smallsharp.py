from check import *
l,b,n,Q,M=functions(A)
A1=[prod(n0,l0)for n0 in n for l0 in l]
A2=[prod(n0,b0)for n0 in n for b0 in b]
F=Q+M
rng=random.Random(301)
best=(100,None);C=Counter()
for i in range(100000):
 k=rng.randrange(15,43)
 S=sorted(rng.sample(range(42),k))
 if gf_rank(proj(x,S)for x in F)!=15:continue
 a=gf_rank(proj(x,S)for x in A1);bb=gf_rank(proj(x,S)for x in A1+A2)
 C[a,bb]+=1
 if bb<best[0]:
  best=(bb,[A[i]for i in S]);print('best',a,best,flush=True)
print(C)
