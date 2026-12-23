import exact
exact.M=15
from neighbors import *
from graph_check import verify
from graph_linear import linepriv
def Rspaces(P,w=30):
 R={}
 for a in range(1,64):
  i=(a&-a).bit_length()-1
  K=kernel([p^prod(a,(p>>(i*w))&((1<<w)-1),w) for p in P])
  if K:R[a]=K
 return R
def private_data(P):
 Q=orthbasis(coordinates(P,targets(15)),75);assert len(Q)==30
 R={a:(K,[sum(dot(q,x)<<j for j,q in enumerate(Q)) for x in K]) for a,K in Rspaces(P).items()}
 return P,Q,R
def genx(P,R):
 # single products with B taken from a known pure subgroup basis, and all 63 labels
 bs=set()
 for a,K in R.items():
  idx=(a&-a).bit_length()-1
  bs.update((comb(P,k)>>(idx*30))&((1<<30)-1) for k in K)
 for b in sorted(bs):
  for a in range(1,64):yield prod(a,b,30)
def canonicalfast(P):
 B={}
 for v in P:insert(B,v)
 return B
def residue(B,v):
 for i,(b,_) in sorted(B.items(),reverse=True):
  if v>>i&1:v^=b
 return v
if __name__=='__main__':
 seen=set();counts=collections.Counter()
 # Full 1-product enlargement from rank-one products based on existing B basis vectors, seed s2 cut of coordinate 0
 for seed in [2,0]:
  P,Q,R=linepriv(load(seed),1)
  seen.add(canonical(P));ext=set()
  B=canonicalfast(P)
  for n,x in enumerate(genx(P,{a:K for a,(K,pt) in R.items()})):
   r=residue(B,x)
   if not r or r in ext:continue
   ext.add(r);counts['extensions']+=1
   Q=P+[x];Rs=Rspaces(Q);kk=sum(map(len,Rs.values()))-76
   counts['k'+str(kk)]+=1
   if kk<2 or kk==2:continue
   for f in candidates(Q,Rs,limit=10):
    if f==(1<<75):continue
    W=subP(Q,f);key=canonical(W)
    if key in seen:continue
    seen.add(key);counts['neighbors']+=1
    v=verify(*private_data(W));counts[str(v)]+=1
    print("neighbor",seed,len(seen),v,"ext",counts['extensions'],flush=True)
    if v[0]>77 or v[-1]>0 or v[-2]>0:
     print("PROMISING",seed,v,flush=True)
     json.dump(W,open('private-'+str(len(seen))+'.json','w'))
   if counts['extensions']%200==0:print("progress",counts,flush=True)
  print("root",seed,counts,flush=True)
 print("TOTAL",counts,flush=True)
