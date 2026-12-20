from counts import *
import multiprocessing as mp
def one(job):
 p,pr=job;l,d=pr
 P=induced(read(p),l,d)
 G=collections.defaultdict(list)
 for u,v,w in P:
  if all((u,v,w)):G[u].append((v,w))
 R={u:fact(g) for u,g in G.items()}
 n,W=windows(P,SP,3)
 gaps=0;ok=[]
 for F,s,lb,supp in W:
  # Lower bound and feasibility for every cost below s.
  for cost in range(lb,s):
   N=budgets(R,F,cost)
   if N:ok.append([F,s,cost,N])
 return p,l,d,n,len(W),ok
if __name__=="__main__":
 SP=subspaces(3)
 jobs=[(p,pr) for p in (f"s{i}.json" for i in range(6)) for pr in read_cuts(p)["best"]]
 with mp.Pool(4) as pool:
  out=list(pool.imap(one,jobs,chunksize=4))
 print("cuts",len(out),"plane tests",sum(x[3] for x in out),"remaining from scalar bounds",sum(x[4] for x in out),"remaining from budgets",sum(len(x[5]) for x in out))
 json.dump(out,open("all3.out.json","w"))
