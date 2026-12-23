from exact import *
def lift_func(P,ar,parts,T,fs):
 N=len(P);rows=[]
 for i,S in enumerate(parts):
  val=dict(fs).get(i,0)
  rows.extend(x|(((val>>j)&1)<<N) for j,x in enumerate(S))
 B={}
 for x in rows:
  z=insert(B,x&((1<<N)-1),x>>N);assert not z
 f=0
 for j,(b,c) in sorted(B.items()):
  if dot(f,b)!=c:f^=1<<j
 assert all(not dot(f,t) for t in T)
 assert f and len(trial(dict(zip(ar,parts)),f))==N-1
 return f
def candidates(P,R,limit=20):
 ar,parts,K,T,data=restrict(P,R);k=len(K)
 if isinstance(data,tuple):
  yield lift_func(P,ar,parts,T,[(data[1],data[2])]);return
 domains=[(i,p) for i,d in enumerate(data) for p in d]
 n=0
 def rec(start,chs,span,s):
  nonlocal n
  for ii in range(start,len(domains)):
   i,p=domains[ii]
   if chs and i<=chs[-1][0]:continue
   if p==s:
    cand=f_for_circuit(P,ar,parts,K,data,chs+[(i,p)])
    if cand:
     n+=1
     yield lift_func(P,ar,parts,T,cand)
     if n>=limit:return
   elif p not in span and len(chs)<k:
    yield from rec(ii+1,chs+[(i,p)],span|{x^p for x in span},s^p)
    if n>=limit:return
 yield from rec(0,[],{0},0)
def subP(P,f):
 i=(f&-f).bit_length()-1
 return [p^(P[i] if f>>j&1 else 0) for j,p in enumerate(P) if j!=i]
def canonical(P):
 B={}
 for p in P:insert(B,p)
 for i in sorted(B):
  p,_=B[i]
  for j in B:
   if j>i and B[j][0]>>i&1:B[j]=(B[j][0]^p,0)
 return tuple(B[i][0] for i in sorted(B))
if __name__=='__main__':
 # Accumulate seam one-product extension trials on eight distinct pairs. For each retain up to 20 discovered circuit candidates.
 roots=[glued(load(i),load(j),0,0) for i,j in [(0,0),(0,3),(0,4),(0,5),(2,2),(3,3),(4,5)]]
 seen=set();counts=collections.Counter()
 for ri,P in enumerate(roots):
  if len(P)!=154:continue
  orig=canonical(P);seen.add(orig)
  ext=set()
  for a in range(1,64):
   for b in [1,1<<31,1|(1<<31)]:
    x=prod(a,b,62)
    Q=P+[x]
    if len(basis(Q))!=155:continue
    key=canonical(Q)
    if key in ext:continue
    ext.add(key);counts['extensions']+=1
    R=ownrank(Q);counts['k'+str(sum(map(len,R.values()))-155)]+=1
    for f in candidates(Q,R):
     if f==1<<154:continue
     W=subP(Q,f);key=canonical(W)
     if key in seen:continue
     seen.add(key);counts['neighbors']+=1
     print("NEIGHBOR",ri,a,b,'rel',sum(map(len,R.values()))-155,'counts',counts,flush=True)
     f2,k,n=findf(W,ownrank(W))
     if f2 is not None:
      print("HIT 153",ri,a,b);assert solve(W,ownrank(W),f2,'hit153.json');raise SystemExit
  print("root",ri,"ext",len(ext),counts,flush=True)
 print("TOTAL",counts,flush=True)
