"""Intersection graph of the Omega row spaces for HK5-HK8 over F_101 (edges with dim of left-factor intersection). Run from the repository root."""
import json,itertools,sys
P=101
def rank(rows):
  a=[[x%P for x in r] for r in rows];k=0
  for j in range(len(a[0]) if a else 0):
    p=next((i for i in range(k,len(a)) if a[i][j]),None)
    if p is None: continue
    a[k],a[p]=a[p],a[k];iv=pow(a[k][j],P-2,P);a[k]=[x*iv%P for x in a[k]]
    for i in range(len(a)):
      if i!=k and a[i][j]:
        t=a[i][j];a[i]=[(x-t*y)%P for x,y in zip(a[i],a[k])]
    k+=1
  return k
for m in (5,6,7,8):
  T=[[ [[int(x) for x in r] for r in t[k]] for k in 'uvw'] for t in json.load(open(f'verfahren/3x2x{m}-r{5*m}-hk71.json'))['products']]
  Om=[i for i,(A,B,C) in enumerate(T) if rank(A)==2 and rank(B)==2]
  R={i:T[i][1] for i in Om}; H={i:[list(c) for c in zip(*T[i][0])] for i in Om}
  edges=[];bad=[]
  for t,u in itertools.combinations(Om,2):
    dR=4-rank(R[t]+R[u]); dH=4-rank(H[t]+H[u])
    if dR>0: edges.append((t,u,dR,dH))
    if dR>1: bad.append((t,u))
  # triple points: y in R_t∩R_u∩R_v
  trip=[(t,u,v) for t,u,v in itertools.combinations(Om,3) if rank(R[t]+R[u])==3 and rank(R[t]+R[u]+R[v])<=3 and 6-rank(R[t]+R[u]+R[v])>=0 and rank(R[t]+R[v])==3 and rank(R[u]+R[v])==3 and (rank(R[t])+rank(R[u])+rank(R[v])-rank(R[t]+R[u]+R[v]))>=3]
  deg={i:sum(1 for e in edges if i in e[:2]) for i in Om}
  print(f'HK{m}: Omega={len(Om)} edges={[(e[0],e[1],e[3]) for e in edges]} degrees={sorted(deg.values())} equal-rowspaces={bad}')
