from source import *
from itertools import permutations,combinations_with_replacement
def frames():
 return list(permutations((1,2,3)))
def xform(S,x):
 return (S[0] if x&1 else 0)^(S[1] if x&2 else 0)
def model(labels):
 m=15;R=[0]*3;O=[];U=[]
 for k,h in enumerate(labels):
  if h==6:
   P,R0,U0=construct(3,1,[]);S=(1,2,3)
  else:
   P,R0,U0=constructZ(3,1,[]);S=frames()[h]
  Si=tuple(next(i for i in (1,2,3) if xform(S,i)==j) for j in (1,2,3))
  for j,r in enumerate(R0):R[S[j]-1]|=r<<(3*k)
  U.extend(u<<(3*k) for u in U0)
  for t in P:
   a=sum(xform(S,(t.left>>(2*i))&3)<<(2*i) for i in range(3))
   br=[(t.right>>(3*i))&7 for i in range(2)]
   b=sum(((br[0] if Si[i]&1 else 0)^(br[1] if Si[i]&2 else 0))<<(m*i+3*k) for i in range(2))
   w=sum(((t.out>>(3*i))&7)<<(m*i+3*k) for i in range(3))
   O.append(Term(S[t.j]-1,a,b,w))
 return O,R,U
def chk(m,O,R,U):
 assert len(O)==2*m+2*len(U)
 assert rk(t.right for t in O)==2*m
 assert rk((t.out&((1<<(2*m))-1)) for t in O)==2*len(U)
 assert rk(group_product(t,m) for t in O)==len(O)
 assert rk(U)==len(U)
 for j in range(3):
  P=[t for t in O if t.j==j]
  assert rk(t.out for t in P)==len(P)
  assert len(P)==m-R[j].bit_count()+rk(t.out&((1<<(2*m))-1) for t in P)
 for l in range(6):
  for b in (list(range(2*m)) if l>=4 else []):
   assert brent(1<<l,1<<b,m)==evaluate(O,1<<l,1<<b)
  for v in U:
   for b in (v,v<<m):assert brent(1<<l,b,m)==evaluate(O,1<<l,b)
def cut(m,O,R,U,l,d):
 p=(d&-d).bit_length()-1
 js=[i for i in range(m) if i!=p]
 E=[(1<<i)^(d if l>>i&1 else 0) for i in js]
 def cv(v):return sum(dot(v,e)<<j for j,e in enumerate(E))
 def cw(v):
  v^=d if v>>p&1 else 0
  return sum(((v>>i)&1)<<j for j,i in enumerate(js))
 def apply(x,n,f):return sum(f((x>>(m*i))&((1<<m)-1))<<((m-1)*i) for i in range(n))
 Q=[Term(x.j,x.left,apply(x.right,2,cv),apply(x.out,3,cw)) for x in O]
 return [t for t in Q if t.right and t.out],[sum(1<<j for j,i in enumerate(js) if r>>i&1) for r in R],[cw(u) for u in U]
def ray(x,n,m):
 s={(x>>(i*m))&((1<<m)-1) for i in range(n)}-{0}
 return next(iter(s)) if len(s)==1 else 0
def powers(r):
 v=r
 while v:
  yield v
  v=(v-1)&r
def cuts(m,O,R,U):
 L={};D={}
 for i,x in enumerate(O):
  a,b=ray(x.right,2,m),ray(x.out,3,m)
  if a:L[a]=L.get(a,0)|(1<<i)
  if b:D[b]=D.get(b,0)|(1<<i)
 for r in R:
  Ls=[a for a in L if a&r==a and not any(dot(a,u) for u in U)]
  Ds=[b for b in D if b&r==b]
  for a in Ls:
   nq=L[a].bit_count()
   for b in (powers(r) if nq==2 else Ds):
    if dot(a,b) and (L[a]|D.get(b,0)).bit_count()==2:yield a,b
  for b in Ds:
   if D[b].bit_count()!=2:continue
   for a in powers(r):
    if a not in L and dot(a,b) and not any(dot(a,u) for u in U):yield a,b
if __name__=="__main__":
 import json
 tested=first=good=0
 for labels in combinations_with_replacement(range(7),5):
  O,R,U=model(labels);tested+=1
  if tested==1 or 6 in labels:chk(15,O,R,U)
  for l,d in cuts(15,O,R,U):
   P,S,V=cut(15,O,R,U,l,d)
   try:chk(14,P,S,V)
   except AssertionError:continue
   first+=1
   for a,b in cuts(14,P,S,V):
    Q,T,W=cut(14,P,S,V,a,b)
    try:chk(13,Q,T,W)
    except AssertionError:continue
    print("HIT",labels,l,d,a,b,[r.bit_count() for r in T],flush=True)
    json.dump({'labels':labels,'cuts':[(l,d),(a,b)],'T':T,'W':W,'terms':[[q.j,q.left,q.right,q.out] for q in Q]},open("36ausser.json","w"))
    exit()
 print("label multisets, valid first cuts",tested,first)
