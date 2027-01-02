from check import *
l,b,n,Q,M=functions(A)
a1=list(gfbase(prod(nn,ll)for nn in n for ll in l).values());assert len(a1)==8
F=Q+M
def proj_support(rows,S):return gf_rank(proj(x,S)for x in rows)
G=[]
for i in range(8):
 for rem in range(4**i):
  c=(1<<(2*i))|rem
  f=gflin(a1,c);S=[i for i in range(42)if val(f,i)==0]
  if len(S)>=15 and proj_support(F,S)==15:
   G.append((c,sum(1<<j for j in S)))
print('one survivor',len(G),flush=True)
cases=Counter();w=None
for i,(c,S) in enumerate(G):
 for d,T in G[:i]:
  V=S&T
  if V.bit_count()<15:continue
  # all 4 projective combinations belong to G if F rank15
  q=proj_support(F,[j for j in range(42)if V>>j&1]);cases[q]+=1
  if q==15:
   w=(c,d,[A[j]for j in range(42)if V>>j&1]);break
 if w:break
print(cases,'two witness',w,flush=True)
