from graph_check import *
def linepriv(seed,s):
 j=s.bit_length()-1
 def cutlin(b):
  u=b&65535;v=b>>16
  if u>>j&1:u^=s
  if v>>j&1:v^=s
  # highest pivot j may be below 15. delete pivot from both coordinates
  return cut(u|(v<<16),16,j)
 P=basis(prod(a,cutlin(b),30) for a,b,c in seed)
 assert len(P)==75
 Q=orthbasis(coordinates(P,targets(15)),75);assert len(Q)==30
 R={}
 for a in range(1,64):
  i=(a&-a).bit_length()-1
  K=kernel([p^prod(a,(p>>(i*30))&((1<<30)-1),30) for p in P])
  if K:
   pts=[sum(dot(q,x)<<j for j,q in enumerate(Q)) for x in K]
   assert len(basis(pts))==len(K);R[a]=(K,pts)
 return P,Q,R
if __name__=='__main__':
 hist=collections.Counter()
 for i in [0,2,3,4,5]:
  S=load(i);test(S,16)
  for s in map(int,open(f'cut{i}.txt.bestdir')):
   v=verify(*linepriv(S,s));hist[v]+=1
   print(i,s,*v,flush=True)
 print("TOTAL",hist,flush=True)
