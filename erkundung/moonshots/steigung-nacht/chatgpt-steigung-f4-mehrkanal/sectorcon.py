from multichannel import *
cons=[]
for c,S in G:
 I=[j for j in range(42)if S>>j&1]
 PP=list(gfbase(proj(x,I)for x in a1).values());FF=[proj(x,I)for x in F]
 Ann=gfker([en([val(f,j)for f in FF])for j in range(len(I))])
 for f in PP:
  for a in Ann:
   p=prod(f,a)
   cons.append(sum(val(p,i)<<(2*j)for i,j in enumerate(I)))
K=gfker([en([val(f,j)for f in cons])for j in range(42)])
active=[j for j in range(42)if any(val(f,j)for f in K)]
print('universal compatible sector conductor dim',len(K),'active',len(active))
if len(active)==42:print('global nonzero generic section exists')
