from transfer import *
def flower(tag):
 m,T=load(tag);K=local(T);V={a:(canonical(B),canonical(C))for a,(B,C)in K.items()}
 count=Counter();examples=[]
 for a in range(1,64):
  if not V[a][0]:continue
  pairs=[(b,b^a)for b in range(1,64)if b<(b^a)]
  for (b,c),(d,e) in combinations(pairs,2):
   g=[]
   for j in range(2):
    rest=basis(sum((list(V[z][j])for z in (b,c,d,e)),[]))
    g.append(len(V[a][j])+len(rest)-rank(list(V[a][j])+rest))
   count[tuple(x>0 for x in g)]+=1
   if all(g)and len(examples)<3:examples.append((a,b,c,d,e,g))
 print(tag,'two triangles flower',dict(sorted(count.items())),'examples',examples,flush=True)
if __name__=='__main__':
 for tag in ('s0.json','k4-actual.json','mixed-mult.json'):flower(tag)
