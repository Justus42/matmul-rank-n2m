from pilot import *
# quotient C in V=F2^6 ⊗ F2^2
CS=targets(1);QB={}
for v in CS:insert(QB,v)
keep=[i for i in range(12) if i not in QB]
def qv(v):
 for i,(b,_) in sorted(QB.items(),reverse=True):
  if v>>i&1:v^=b
 return sum(((v>>i)&1)<<j for j,i in enumerate(keep))
def unq(v):return sum(((v>>j)&1)<<i for j,i in enumerate(keep))
Ls={a:[qv(prod(a,b,2)) for b in [1,2]] for a in range(1,64)}
assert all(len(basis(L))==2 for L in Ls.values())
def priv(seed,j):
 P=basis(prod(a,cut(b,16,j),30) for a,b,c in seed)
 assert len(P)==75
 Q=orthbasis(coordinates(P,targets(15)),75);assert len(Q)==30
 R={}
 for a in range(1,64):
  i=(a&-a).bit_length()-1
  K=kernel([p^prod(a,(p>>(i*30))&((1<<30)-1),30) for p in P])
  if K:
   pts=[sum(dot(q,x)<<j for j,q in enumerate(Q)) for x in K]
   assert len(basis(pts))==len(K)
   R[a]=(K,pts)
 assert sum(len(v[0]) for v in R.values())==77
 return P,Q,R
def block_eq(R,bad=0,eta=0):
 rr=[]
 for a,(K,pts) in R.items():
  L=Ls[a]+([eta] if a==bad else [])
  for f in orthbasis(L,9):
   rr.extend(prod(f,x,30) for x in pts)
 return rr
def dims(P,Q,R):
 # Common independent equations for all except bad group
 allrr={a:[prod(f,x,30) for f in orthbasis(Ls[a],9) for x in pts] for a,(K,pts) in R.items()}
 base=basis(sum(allrr.values(),[]))
 print("all-good dim",270-len(base),flush=True)
 hist=collections.Counter();maxdim=0;data=[]
 for a in R:
  base=basis(sum([v for b,v in allrr.items() if b!=a],[]))
  bdim=270-len(base)
  # quotient eta by L_A: 127 nonzero cosets; choose canonical rep
  L=basis(Ls[a]);B={}
  for v in L:insert(B,v)
  etas=set()
  for e in range(1,512):
   for j,(b,_) in sorted(B.items(),reverse=True):
    if e>>j&1:e^=b
   if e:etas.add(e)
  assert len(etas)==127
  for e in sorted(etas):
   rows=base+[prod(f,x,30) for f in orthbasis(Ls[a]+[e],9) for x in R[a][1]]
   dim=270-len(basis(rows));hist[dim]+=1
   maxdim=max(dim,maxdim)
   if dim>0:data.append((a,e,dim))
  print("a",a,"drop dim",bdim,"max eta dim",max(x[2] for x in data if x[0]==a) if any(x[0]==a for x in data) else 0,flush=True)
 print("HIST",hist,"MAX",maxdim,flush=True)
 return data
if __name__=='__main__':
 for i in (0,2):
  print("seed",i,flush=True);P,Q,R=priv(load(i),0)
  d=dims(P,Q,R)
  json.dump(d,open(f'graph-dims-{i}.json','w'))
