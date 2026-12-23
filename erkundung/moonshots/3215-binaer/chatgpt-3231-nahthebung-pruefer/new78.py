from private_neighbors import private_data
from graph import *
P=json.load(open('private-68.json'));P,Q,R=private_data(P)
eq={a:[prod(f,x,30) for f in orthbasis(Ls[a],9) for x in pts] for a,(K,pts) in R.items()}
G=basis(sum(eq.values(),[]));r=len(G);print("base",len(G),flush=True)
for k in (1,2,3):
 hist=collections.Counter();hits=[]
 for A in itertools.combinations(eq,k):
  rows=basis(sum((v for a,v in eq.items() if a not in A),[]));d=r-len(rows)
  hist[d]+=1
  if d:hits.append((A,d))
 print(k,hist,"hits",len(hits),hits[:100],flush=True)
 json.dump(hits,open(f'new78-{k}.json','w'))
