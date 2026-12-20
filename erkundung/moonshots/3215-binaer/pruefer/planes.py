from shared import *
def subspaces(k):
 return sorted({tuple(sorted(span(x)[1:])) for x in itertools.combinations(range(1,64),k) if len(basis(x))==k})
def windows(P,SP,k):
 G=collections.defaultdict(list)
 for u,v,w in P:
  if all((u,v,w)):G[u].append((v,w))
 R={u:fact(g) for u,g in G.items()}
 S={u:len(R.get(u,[])) for u in range(64)}
 remain=[];tested=0
 for F in SP:
  support=tuple(u for u in F if S[u])
  if len(basis(support))<k:continue
  C=basis(F)
  # Dual restrictions: avoid using dot pairing against C, which can be degenerate.
  vals={0:0}
  for j,v in enumerate(C): vals.update({u^v:x^(1<<j) for u,x in list(vals.items())})
  A=[fact(sum((R[u] for u in support if (vals[u]&z).bit_count()%2),[])) for z in range(1,1<<k)]
  s=sum(S[u] for u in support)
  rr=[len(a) for a in A]
  fl=max(len(basis([t[i] for a in A for t in a])) for i in [0,1])
  lb=max(max(rr),fl,(sum(rr)+(1<<(k-1))-1)//(1<<(k-1)))
  tested+=1
  if lb<s:remain.append((F,s,lb,support))
 return tested,remain
if __name__=="__main__":
 SP=subspaces(3);assert len(SP)==1395
 out=[]
 for p in (f"s{i}.json" for i in [0,2]):
  S=read(p)
  for l,d in read_cuts(p)["best"]:
   n,R=windows(induced(S,l,d),SP,3)
   out.append([p,l,d,n,R])
 print("cuts",len(out),"plane tests",sum(x[3] for x in out),"remaining",sum(len(x[4]) for x in out),flush=True)
 from collections import Counter
 print(Counter((s,lb,len(supp)) for *_,r in out for F,s,lb,supp in r),flush=True)
 json.dump(out,open("planes.out.json","w"))
