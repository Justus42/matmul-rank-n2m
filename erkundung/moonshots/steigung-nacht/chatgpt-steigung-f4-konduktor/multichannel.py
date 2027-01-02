from check import *
l,b,n,Q,M=functions(A)
a1=list(gfbase(prod(nn,ll)for nn in n for ll in l).values());assert len(a1)==8
F=Q+M
Frow=[en([val(f,j)for f in F])for j in range(42)]
Prow=[en([val(f,j)for f in a1])for j in range(42)]
# Use independent basis of FQ: Q+M indeed 15
assert gf_rank(Frow)==15
def Szero(c):
 f=gflin(a1,c);return sum(1<<j for j in range(42)if val(f,j)==0)
def subrows(S,rows):return [r for j,r in enumerate(rows)if S>>j&1]
G=[]
for i in range(8):
 for rem in range(4**i):
  c=(1<<(2*i))|rem;S=Szero(c)
  if S.bit_count()>=15 and gf_rank(subrows(S,Frow))==15:G.append((c,S))
def xt(x,xi,n):
 return sum(x<<(2*n*j)for j in range(2)if xi>>j&1)
def prof2(S):
 F2w=[];P2w=[]
 for i,mask in zip((1,2,3),S):
  F2w.extend(xt(r,i,15)for r in subrows(mask,Frow))
  P2w.extend(xt(r,i,8)for r in subrows(mask,Prow))
 return gf_rank(F2w),gf_rank(P2w)
hist=Counter()
for (x,Sx),(y,Sy),(z,Sz) in itertools.combinations(G,3):
 p=prof2([Sy&Sz,Sx&Sz,Sx&Sy]);hist[p]+=1
 if p[0]==30 and p[1]<14:
  print('COUNTERMODEL',p,hex(x),hex(y),hex(z));break
print('triples among 14 scalar relation candidates',hist)
