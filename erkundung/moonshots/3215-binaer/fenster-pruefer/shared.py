from local import *
def fact(G):
 return [(v,w) for v,w in compress(G,30)]
def tsums(F):
 B=span(F)
 return B,{v:j for j,v in enumerate(B)}
def share(P):
 G=collections.defaultdict(list)
 for u,v,w in P:
  if u and v and w:G[u].append((v,w))
 R={u:fact(g) for u,g in G.items()}
 D={u:[tsums([t[i] for t in tups]) for i in [0,1]] for u,tups in R.items()}
 for a,b in itertools.combinations(R,2):
  va,wa=map(lambda x:x[1],D[a]);vb,wb=map(lambda x:x[1],D[b])
  for v in va.keys()&vb.keys()-{0}:
   for w in wa.keys()&wb.keys()-{0}:
    if (va[v]&wa[w]).bit_count()%2 and (vb[v]&wb[w]).bit_count()%2:
     return comp(P+[(a,v,w),(b,v,w),(a^b,v,w)],0),(a,b,v,w)
 return None
def test():
 for p in (f"s{i}.json" for i in range(6)):
  S=read(p);F=read_cuts(p)
  for l,d in F["best"]:
   Q=induced(S,l,d);res=share(Q)
   if res:
    T,data=res
    return hit(T,(p,l,d,data))
  L=set(F["L"]);D=set(F["D"])
  print(p,len(F["best"]),collections.Counter((l in L,d in D) for l,d in F["best"]),flush=True)
if __name__=="__main__":test()

