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
 if any(t and f==T for t,f in zip(targets,F)):return ()
 A=set()
 for r,V,I in offspaces(g):
  if H in V and z in I[pr[P]] and all(t in I[pr[f]] for t,f in zip(targets,F)):
   W=[v for v in V if any(not ((v&((1<<g)-1) if t&1 else 0)^(v>>g if t&2 else 0)) for t in (1,2,3))]
   A.add((r,r-rank(W)))
 return tuple(sorted(A))

def extend(L,F):
 opts=[]
 for T,W,Z in L:
  A=[(0,0,())]
  for x in W:
   A.extend((c,s,(x,)) for c,s in opt(T,(x,),1&Z[x],F))
  if len(W)==3:
   B=basis(W)
   z=sum(Z[x]<<i for i,x in enumerate(B))
   A.extend((c,s,B) for c,s in opt(T,B,z,F))
  opts.append(A)
 if sum(max(len(B) for c,s,B in O) for O in opts)<6:return False
 def go(i,S,c,h):
  if c>7 or h>1:return False
  if len(S)==6:return True
  if i==len(opts):return False
  if len(S)+sum(max(len(B) for c,s,B in o) for o in opts[i:])<6:return False
  for d,t,B in opts[i]:
   W=basis((*S,*B))
   if len(W)==len(S)+len(B) and go(i+1,W,c+d,h+t):return True
  return False
 return go(0,(),0,0)

def main():
 nalpha=nposs=ns=0;C={}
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
   b=[alpha[j]^alpha[j+1] for j in (0,2,4)]
   R=basis((b[0]^b[1],b[0]^b[2]))
   w=(len(R),1 in {0,*R,*([R[0]^R[1]] if len(R)==2 else [])})
   C[w]=C.get(w,0)+1
   if ns<=3:print('Zeuge eines lokalen Rests:',alpha,L)
 print('Vergleichsbelegungen:',nalpha,'voller Dualraum:',nposs,'lokal realisierbar:',ns)
if __name__=='__main__':main()
