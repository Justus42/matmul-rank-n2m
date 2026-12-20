from counts import *
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
def system(R,F):
 C=basis(F); coords={0:0}
 for j,v in enumerate(C): coords.update({u^v:x^(1<<j) for u,x in list(coords.items())})
 val=lambda z,u:(z&coords[u]).bit_count()%2
 A={z:fact(sum((R.get(u,[]) for u in F if val(z,u)),[])) for z in range(1,16)}
 RR={z:len(a) for z,a in A.items()}
 rows=[[1]*15];lo=[0]
 for d in (1,2,3,4):
  DD=sub4[d]
  for Z in DD:
   cnt=[int(any(val(z,u) for z in Z)) for u in F]
   flat=max(len(basis([t[i] for z in Z for t in A[z]])) for i in [0,1])
   b=max(flat,(sum(RR[z] for z in Z)+(1<<(d-1))-1)//(1<<(d-1)))
   rows.append(cnt);lo.append(b)
 return np.array(rows),np.array(lo)
if __name__=="__main__":
 sub4={d:sorted({tuple(sorted(span(x)[1:])) for x in itertools.combinations(range(1,16),d) if len(basis(x))==d}) for d in range(1,5)}
 for p in (f"s{i}.json" for i in [0,2]):
  S=read(p);l,d=read_cuts(p)["best"][0]
  P=induced(S,l,d);G=collections.defaultdict(list)
  for u,v,w in P:
   if all((u,v,w)):G[u].append((v,w))
  R={u:fact(g) for u,g in G.items()}
  sol=[];fail=0
  for F,s,lb,su in json.load(open(p+".4")):
   A,b=system(R,F); b[0]=s-1
   ans=milp(np.zeros(15),integrality=np.ones(15),bounds=Bounds(0,s-1),constraints=LinearConstraint(A,b,[s-1]+[np.inf]*(len(b)-1)))
   if ans.success:
    Y=np.round(ans.x).astype(int);assert Y.sum()==s-1 and np.all(A@Y>=b)
    sol.append((F,s,lb,Y.tolist()))
   elif ans.status==2:fail+=1
   else:raise ValueError(ans)
  print(p,len(sol),fail,collections.Counter((s,lb) for F,s,lb,Y in sol),flush=True)
  json.dump(sol,open(p+".4sol","w"))
