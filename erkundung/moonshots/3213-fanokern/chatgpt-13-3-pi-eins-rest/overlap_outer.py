"""j=12, kappa=9, overlap one, surviving outside transverse vector."""
from itertools import product, permutations
from functools import lru_cache
from localblock import offspaces,proj,out,mv,basis,rank

Q=tuple(range(2,8));P=1
Fsets=tuple((a,b,c) for a,b,c in permutations(range(1,8),3) if a^b^c)
# Only order of the three outer-correction directions changes their free right values.
Fsets=tuple(F for F in Fsets if F==tuple(sorted(F)))

@lru_cache(None)
def opt(T,B,z,F):
 pr=proj(T)
 i=next(x for x in range(1,8) if pr[x]==1);j=next(x for x in range(1,8) if pr[x]==2)
 g=len(B);H=mv(i,B)|(mv(j,B)<<g)
 targets=[out(f,B) for f in F]
 if any(t and f==T for t,f in zip(targets,F)):return 100
 for r,V,I in offspaces(g):
  if H in V and z in I[pr[P]] and all(t in I[pr[f]] for t,f in zip(targets,F)):
   return r
 return 100

def extend(L,F):
 opts=[]
 for T,W,Z in L:
  A=[(0,())]
  for x in W:
   c=opt(T,(x,),1&Z[x],F)
   if c<=7:A.append((c,(x,)))
  if len(W)==3:
   # Z[x] is a bit indexed by the chosen basis coordinate.
   B=basis(W)
   z=sum(Z[x]<<i for i,x in enumerate(B))
   c=opt(T,B,z,F)
   if c<=7:A.append((c,B))
  opts.append(A)
 if sum(max(len(B) for c,B in O) for O in opts)<6:return False
 def go(i,S,c):
  if c>7:return False
  if len(S)==6:return True
  if i==len(opts):return False
  if len(S)+sum(max(len(B) for c,B in o) for o in opts[i:])<6:return False
  for d,B in opts[i]:
   W=basis((*S,*B))
   if len(W)==len(S)+len(B) and go(i+1,W,c+d):return True
  return False
 return go(0,(),0)

def main():
 nalpha=nposs=ns=0
 # Row b is a functional on the three coordinates of the shared right relation.
 # Gauge: subtract the comparison coefficient of the first Omega.
 mask=[[((a&q).bit_count()%2) for q in Q] for a in range(8)]
 for tail in product(range(8),repeat=5):
  alpha=(0,)+tail
  L=[]; allrows=[]
  for T in range(1,8):
   W=[];Z={}
   i=next(j for j,q in enumerate(Q) if q!=T)
   for b in range(1,8):
    if (b&T).bit_count()%2:continue
    for a in range(8):
     h0=mask[a][i]^((b&alpha[i]).bit_count()%2)
     if any(mask[a][j]^((b&alpha[j]).bit_count()%2)!=h0 for j,q in enumerate(Q) if q!=T):continue
     x=a|(b<<3);W.append(x)
     Z[x]=(h0^mask[a][Q.index(T)]^((b&alpha[Q.index(T)]).bit_count()%2)) if T!=P else 0
   if W:
    assert len(W) in (1,3)
    allrows.extend(W);L.append((T,W,Z))
  nalpha+=1
  if rank(allrows)!=6:continue
  nposs+=1
  if any(extend(L,F) for F in Fsets):
   ns+=1
   if ns<=3:print('Zeuge eines lokalen Rests:',alpha,L)
 print('Vergleichsbelegungen:',nalpha,'voller Dualraum:',nposs,'lokal realisierbar:',ns)
if __name__=='__main__':main()
