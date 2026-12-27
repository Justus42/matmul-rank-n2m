"""Find generators of label automorphisms preserving the canonical exceptional T."""
from linear import *
import sys
T=[65793,98342,86656,524288,64,8192];B=basis(T)
cols=[]
for i in range(7):
 for j in range(7):
  x=0
  for k,t in enumerate(T):
   v=sum((((t>>(7*r+i))&1)<<(7*r+j)) for r in range(3))
   x|=red(v,B)<<(21*k)
  cols.append(x)
K=mapker(cols)
G=[]
for F in span(K):
    a=tuple((F>>(7*i))&127 for i in range(7))
    if rk(a)==7:G.append(a)
I=tuple(1<<j for j in range(7));H={I};gens=[]
for g in sorted(G):
    if g in H:continue
    gens.append(g);stack=list(H)
    while stack:
        x=stack.pop()
        for a in gens:
            y=tuple(lincomb(a,c) for c in x)
            if y not in H:H.add(y);stack.append(y)
assert H==set(G)
print('endo',len(K),'aut',len(G),'generators',len(gens))
with open(sys.argv[1],'w') as F:
    for g in gens:F.write(' '.join(map(str,g))+'\n')
