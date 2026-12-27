"""Outer Fano residual patterns after exact 2-dimensional loss. No enumeration of H curves."""
from itertools import combinations, product
from collections import Counter
import json
from pathlib import Path
P=range(1,8)
def basis(xs):
 d={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in d:x^=d[k]
   else:d[k]=x;break
 return d
def red(x,d):
 for k in sorted(d,reverse=True):
  if x>>k&1:x^=d[k]
 return x
def rk(xs):return len(basis(xs))
def ker(rows,n):
 d=basis(rows);out=[]
 for j in range(n):
  if j in d:continue
  x=1<<j
  for k in sorted(d):
   if (x&d[k]).bit_count()%2:x|=1<<k
  out.append(x)
 return out
def dot(x,y):return (x&y).bit_count()%2
def powers(d):return [(a,b,d-a-b) for a in range(d+1) for b in range(d-a+1)]
M=powers(3)
def ev(m,p):
 return int(all(not e or p>>i&1 for i,e in enumerate(m)))
def val(p):return sum(ev(m,p)<<j for j,m in enumerate(M))
def grad(p,k):
 out=0
 for j,m in enumerate(M):
  if m[k]%2:
   v=list(m);v[k]-=1;out|=ev(v,p)<<j
 return out
def gradient(p):return [grad(p,k) for k in range(3)]
# Check the three Klein minors generate the cubic vanishing space at all seven points.
I=ker([val(p) for p in P],10)
assert len(I)==3
minor=[]
for i,j in [(0,1),(0,2),(1,2)]:
 a=[0]*3;b=[0]*3;a[i]=2;a[j]=1;b[i]=1;b[j]=2
 minor.append((1<<M.index(tuple(a)))^(1<<M.index(tuple(b))))
assert rk(minor)==3 and all(red(x,basis(I))==0 for x in minor)
# derivative map V0/<p> -> cotangent has rank2 at all p.
# coordinates R wedge Q = (x1*x2*(x1+x2),x0*x2*(x0+x2),x0*x1*(x0+x1)).
mi=[minor[2],minor[1],minor[0]]
for p in P:
 mat=[sum(dot(a,f)<<j for j,f in enumerate(mi)) for a in gradient(p)]
 assert rk(mat)==2 and all(dot(p,x)==0 for x in mat)
print('cubic Fano ideal rank',len(I),'derivative ranks',7,'x2')
# List necessary possibilities for a=b=0, g not in I3. All constraints are
# F2-linear on cubic g; existence over the infinite field is equivalent to
# each required nonzero evaluation / derivative not identically zero on solution space.
out=[];hist=Counter()
for b in (1,2,3):
 for base in combinations(P,b):
  if b==3 and rk(base)<3:continue
  for support_n in range(1,b+1):
   for support in combinations(base,support_n):
    # t_p for base point gradients. 3 distinct -> simple. Two distinct -> no rank 0.
    ts=(2,) if b==3 else (1,2) if b==2 else (0,1,2)
    for ranks in product(ts,repeat=support_n):
     budget=3-sum(ranks)
     if budget<0:continue
     nonbase=[p for p in P if p not in base]
     for nonsing in combinations(nonbase,budget):
      rows=[val(p) for p in P if p not in support]
      rows +=[x for p in nonbase if p not in nonsing for x in gradient(p)]
      K=ker(rows,10)
      if not all(any(dot(val(p),x) for x in K) for p in support):continue
      if not all(any(dot(y,x) for x in K for y in gradient(p)) for p in nonsing):continue
      hist[(b,support_n,ranks,budget)]+=1
      out.append(dict(base=base,support=support,base_gradient_ranks=ranks,nonsingular_nonbase=nonsing,cubic_space=K))
Path('h7-nonliftable.jsonl').write_text(''.join(json.dumps(x,separators=(',',':'))+'\n' for x in out))
print('nonliftable necessary cubic marks',len(out),sorted(hist.items()))
# Refined dimensions from the rank-one cubic split (proof in report).
# Lifts with a,b nonzero: 3 independent base points, defect one elsewhere, i=1.
# Lifts with a=b=0: 3 independent base points and an additional full h-point, i=2.
# Nonlifts: extra deficits at support and nonsingular nonbase, i=2.
patterns=set()
for B in combinations(P,3):
 if rk(B)<3:continue
 patterns.add((tuple(4 if p in B else 3 for p in P),1))
 for h in P:
  if h not in B:patterns.add((tuple(4 if p in B or p==h else 3 for p in P),2))
for a in out:
 d=[4]*7
 for p,r in zip(a['support'],a['base_gradient_ranks']):d[p-1]-=r
 for p in a['nonsingular_nonbase']:d[p-1]-=1
 patterns.add((tuple(d),2))
assert all(sum(d)-i==23 for d,i in patterns)
print('h7 refined dimension patterns',len(patterns))
# For saturation, local lost points s lie on one binary line; the projected
# local intersection has dimension 2-s and the total fiber codimension i-(2-s).
rows=[];hist=Counter()
for d,i in sorted(patterns):
 for s in range(3):
  it=2-s
  if it>i:continue
  for plane in P:
   pts=[p for p in P if not dot(p,plane)]
   for lost in combinations(pts,s):
    for delta in product(range(i-it+1),repeat=7):
     if sum(delta)!=i-it or any(delta[j]>d[j] for j in range(7)):continue
     rows.append(dict(d=d,i=i,line_normal=plane,lost_local=lost,intersection_prime=it,deficits=delta))
     hist[s]+=1
Path('h7-loss-marks.jsonl').write_text(''.join(json.dumps(x,separators=(',',':'))+'\n' for x in rows))
print('h7 refined labelled loss marks',len(rows),sorted(hist.items()))
