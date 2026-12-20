import json,itertools,collections
import cutbase as a
q=[tuple(a.pack(z[k]) for k in 'uvw') for z in json.load(open('3x2x17-r84-gf2-terms17.json'))['summanden']]
m=17
a.verify(q,m)
for d in (1,2,3):
 X={(0,)}
 for _ in range(d):
  X={tuple(sorted(S+tuple(y^z for z in S))) for S in X for y in range(1,64) if y not in S}
 R=collections.Counter()
 for S in X:
  g=[(u,v,w) for u,v,w in q if u in S]
  if not g:continue
  if len(a.basis(u for u,_,_ in g))!=d:continue
  C=[]
  for t in range(1,64):
   if not any((t&u).bit_count()%2 for u,_,_ in g):continue
   sig=tuple((t&u).bit_count()%2 for u,_,_ in g)
   if any(sig==sign for sign,_ in C):continue
   C.append((sig,len(a.compress([(v,w) for b,(u,v,w) in zip(sig,g) if b],2*m))))
  M={}
  for u,v,w in g:
   for j in a.bits(v):
    M[j]=M.get(j,0)^sum(w<<(3*m*i) for i in a.bits(u))
  rr=len(a.basis(M.values()))
  M={}
  for u,v,w in g:
   for j in a.bits(w):
    M[j]=M.get(j,0)^sum(v<<(2*m*i) for i in a.bits(u))
  ss=len(a.basis(M.values()))
  D=1<<(d-1)
  b=max(rr,ss,(sum(n for _,n in C)+D-1)//D)
  assert b<=len(g)
  R[(len(g)-b==0)]+=1
  if d==3 and b<len(g):
   from test3 import test
   print('remaining',S,'length',len(g),'bound',b,test(S,g,m))
 print('left window dimension',d,'count full, provable same rank, undecided',sum(R.values()),R[True],R[False])
