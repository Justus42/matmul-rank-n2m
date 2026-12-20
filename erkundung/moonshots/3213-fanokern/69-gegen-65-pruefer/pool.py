from mix import *
from pathlib import Path
from itertools import combinations
def products(P):
 return [embed(a,b,26) for a,b,c in P]
def pureFib(B0):
 return [(a,L) for a in range(1,64) if (L:=ker([R(embed(a,1<<j,26),B0) for j in range(26)]))]
def rels(A,D):
 A0,D0=products(A),products(D);Bd=B(D0);P=B(A0+D0)
 F=pureFib(P);keep={};dbg=Counter()
 images={a:[x for _,x in B(R(embed(a,b,26),Bd) for b in L)] for a,L in F}
 for (a,V),(b,W) in combinations(images.items(),2):
  if not V or not W:continue
  C=ker(V+W);dbg[len(C)]+=1
  I=[reduce(xor,[v for i,v in enumerate(V) if c>>i&1],0) for c in C]
  assert len(B(I))==len(I)
  if len(I)>16:raise ValueError(('too many',len(I)))
  for c in span(I)[1:]:keep.setdefault(c,set()).update((a,b))
 hist=Counter(map(len,keep.values()))
 return [len(P),len(B(products(A))),len(Bd),len(B([embed(a,b,26) for a,L in F for b in L])),len(F),len(keep),dict(hist),dict(dbg)], F, keep
if __name__=="__main__":
 A,D=inputs();verify(A);verify(D)
 L=json.load(open('whole.json'));K=sorted(L,key=lambda row:(row[2]['intersections'],row[2]['same_products']),reverse=True)
 cases=[]
 for X,Y in [([1,2,4],[1,2])]+[(x,y) for x,y,z in K[:8]]:
  AA=transform(A,X,Y);S,G,C=rels(AA,D)
  print(X,Y,S,flush=True)
  cases.append([X,Y,S,[(a,[str(z) for z in L]) for a,L in G],[[str(x),sorted(y)] for x,y in sorted(C.items())]])
 json.dump(cases,open('pool.json','w'))
