from left_blocks import *
from common import fi
import random
# Universal right quotient: class independence preserved under exact rank test. Pick cuts with maximal D0 loss.
def vals(rows,m):
 D=[basis(ten(fr[c],z[c],m)for fr,z in rows)for c in range(3)]
 D0=basis(sum(D,[]));C=[ten(fr[0],z[1],m)for fr,z in rows];U=basis(D0+C)
 return D,D0,U

def project(rows,m,v):
 p=v.bit_length()-1
 def f(x):
  if x>>p&1:x^=v
  return (x&((1<<p)-1))|((x>>(p+1))<<p)
 return [(fr,[f(x) for x in z])for fr,z in rows]

def candidate(rows,m,D0,U,R,limit=8000):
 # actual point-color spans, intersections, sums of sparse vectors plus sample random lines
 G=[basis(z[c]for fr,z in rows if fr[c]==P)for P in range(1,8)for c in range(3)]
 K=[fi(A,B)for A,B in combinations(G,2)];V=set()
 for A in G+K:
  if len(A)<=10:V.update(xor(x for i,x in enumerate(A)if u>>i&1)for u in range(1,1<<len(A)))
  else:V.update(A)
 V.update(x for _,z in rows for x in z)
 # exact all directions with at least two independent pure outer points in D0
 N0=null(D0,3*m);L=[null([xor((x>>(j*m))&((1<<m)-1)for j in range(3)if P>>j&1)for x in N0],m)for P in range(1,8)]
 for A,B in combinations(L,2):
  U0=fi(A,B)
  if len(U0)<=16:V.update(xor(x for i,x in enumerate(U0)if u>>i&1)for u in range(1,1<<len(U0)))
  else:V.update(U0)
 VV=list(V);V.update(x^y for x,y in combinations(VV,2) if x!=y and len(VV)<=250)
 for i in range(600):V.add(R.randrange(1,1<<m))
 V.discard(0)
 if len(V)>limit:V=set(R.sample(sorted(V),limit))
 ret=[];o=len(rows)
 for v in V:
  a=3-rank(red(ten(P,v,m),D0)for P in (1,2,4));b=3-rank(red(ten(P,v,m),U)for P in (1,2,4))
  if a==b:ret.append((a,v))
 return ret
if __name__=='__main__':
 R=random.Random(67)
 for Z,l in [((0,1,2),1),((0,1,2,6,2,2),2)]:
  E=left_spaces(Z,l);c,sigma,ba,m,o,X,frames=realization(E,l+1);rows=[(fr,[X[2*j],X[2*j+1],X[2*j]^X[2*j+1]])for j,(fr,f)in enumerate(frames)]
  for i in range(30):
   D,D0,U=vals(rows,m);assert len(U)==len(D0)+o
   gap=3*m-len(U);xi=sum(map(len,D))-len(D0);Q=candidate(rows,m,D0,U,R);cnt=Counter(a for a,v in Q)
   print('left',l,'m',m,'o',o,'gap',gap,'xi',xi,'candidates',cnt,flush=True)
   if not Q:break
   maxa=max(a for a,v in Q);v=R.choice([v for a,v in Q if a==maxa]);print("cut",l,m,v);rows=project(rows,m,v);m-=1
  print('final rate lower bound construction',6-o/m,flush=True)
  D,D0,U=vals(rows,m);N0=null(D0,3*m);L0=[null([xor((x>>(j*m))&((1<<m)-1)for j in range(3)if P>>j&1)for x in N0],m)for P in range(1,8)];print('pair pure-right intersection dimensions',[len(fi(A,B))for A,B in combinations(L0,2)])
  import json
  PTH.joinpath('left%d-shrunk.json'%l).write_text(json.dumps({'m':m,'rows':rows}))
