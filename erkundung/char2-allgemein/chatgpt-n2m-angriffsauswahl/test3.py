import cutbase as a
def comps(n,k):
 if k==1:
  yield (n,);return
 for i in range(n+1):
  for b in comps(n-i,k-1):yield (i,*b)
def test(S,g,m):
 B=a.basis(S); assert len(B)==3
 sm=a.span(B); names={x:i for i,x in enumerate(sm)}
 T=[(names[u],v,w) for u,v,w in g]; r=len(g)-1
 def bc(q):return q.bit_count()&1
 def flat(Q):
  rr=[]
  for h,p,s in [(1,2,2*m),(2,1,3*m)]:
   W={}
   for term in T:
    k=sum(bc(t&term[0])<<i for i,t in enumerate(Q))
    for j in a.bits(term[h]):
     W[j]=W.get(j,0)^sum(term[p]<<(s*i) for i in a.bits(k))
   rr.append(len(a.basis(W.values())))
  return max(rr)
 loads=[len(a.compress([(v,w) for u,v,w in T if bc(t&u)],2*m)) for t in range(1,8)]
 planes={tuple(sorted((t,s,t^s))) for t in range(1,8) for s in range(t+1,8)}
 P=[(P,max(flat(P[:2]),(sum(loads[t-1] for t in P)+1)//2)) for P in planes]
 gap=4*r-sum(loads); hits0=0;hits=0;ex=[]
 for sig in comps(gap,7):
  h=[i+j for i,j in zip(sig,loads)]
  K=[sum(h[t-1] for t in range(1,8) if bc(t&u)) for u in range(1,8)]
  if any(k%2 or k<2*r for k in K):continue
  n=[k//2-r for k in K]
  assert sum(n)==r
  hits0+=1
  if any(sum(n[u-1] for u in range(1,8) if bc(u&t) or bc(u&s))<z for (t,s,_),z in P):continue
  hits+=1
  if len(ex)<4:ex.append(n)
 return dict(ordered_left=sm,loads=loads,gap=gap,feasible_before_pairs=hits0,feasible_after_pairs=hits,samples=ex)
