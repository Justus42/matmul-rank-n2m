from exact4 import *
import multiprocessing as mp
import pilot4counts as pc
def one(job):
 p,pr=job;l,d=pr;P=induced(read(p),l,d)
 G=collections.defaultdict(list)
 for u,v,w in P:
  if all((u,v,w)):G[u].append((v,w))
 R={u:fact(g) for u,g in G.items()}
 n,W=windows(P,SP,4)
 ok=[];nodes=0
 for F,s,lb,supp in W:
  A,b=system(R,F);b[0]=s-1
  ans,k=feasible(A,b,s-1);nodes+=k
  if ans is not None:ok.append([F,s,lb,ans])
 return p,l,d,n,len(W),nodes,ok
if __name__=="__main__":
 SP=subspaces(4)
 pc.sub4={d:sorted({tuple(sorted(span(x)[1:])) for x in itertools.combinations(range(1,16),d) if len(basis(x))==d}) for d in range(1,5)}
 jobs=[(p,pr) for p in (f"s{i}.json" for i in range(6)) for pr in read_cuts(p)["best"]]
 with mp.Pool(4) as pool:
  out=[]
  for x in pool.imap(one,jobs,chunksize=2):
   out.append(x)
   if len(out)%25==0:print("done",len(out),"remaining",sum(len(y[-1]) for y in out),flush=True)
 print("cuts",len(out),"4-space tests",sum(x[3] for x in out),"remaining from scalar bounds",sum(x[4] for x in out),"search nodes",sum(x[5] for x in out),"remaining from budgets",sum(len(x[-1]) for x in out),flush=True)
 json.dump(out,open("all4.out.json","w"))
