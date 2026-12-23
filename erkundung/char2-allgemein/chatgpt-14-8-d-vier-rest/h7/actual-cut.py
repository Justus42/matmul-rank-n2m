import sys, json
from collections import defaultdict, Counter
from itertools import product,combinations
import cut as C
exec(open('pencil-gen.py').read().split("if __name__")[0])
# import hyphenated module with runpy no main
import runpy
R=runpy.run_path('rank1-gen.py')
rank1cases=R['rank1cases'];Pchoices=R['Pchoices'];mods=[('same',model2(7,7,0,0)),('diff22',model2(3,5,0,0)),('diff23',model2(3,7,0,0)),('D3-3',model3(3,0)),('D3-2-3',model3(2,3)),('D3-2-7',model3(2,7))]
# polynomial coefficient vector over outer 3 bits at each degree.
def polmul(l,v):
 c=[0]*(len(v)+1)
 for i,x in enumerate(v):
  if l&1:c[i]^=x
  if l&2:c[i+1]^=x
 return c

def candidates(pts,p,d,LL,PP):
 r=len(pts); pure=[];T=[C.prod(1<<i,1<<(r+j),r)^C.prod(1<<(i+3),1<<j,r) for i in range(3) for j in range(r)]
 for pp in range(1,8):
  allowed=sum(1<<i for i,x in enumerate(pts) if x==pp)
  for a in (pp,pp<<3,pp|(pp<<3)):
   for b in range(1,1<<(2*r)):
    if ((b&((1<<r)-1))|b>>r)&~allowed:continue
    pure.append(C.prod(a,b,r))
 bY=sum((l&1)<<i|((l>>1)<<(r+i)) for i,l in enumerate(LL))
 # bY invisible cut components set 0: differ only on rankone columns whose outer point is p.
 # if a_i not p and p×a_i=d, divided Y error exactly L_i; if p×a_i other, forces b_i=0.
 idx=next(i for i,l in enumerate(LL) if l)
 rows=[]
 for a in range(1,64):
  n=C.cross(a&7,a>>3)
  if not n:continue
  # T(z) coefficients satisfy ell(z)·T(z)=0, check all 64 choices, chi=0/1
  vals={}
  for T0,T1 in product(range(8),repeat=2):
   if dot(a&7,T0) or (dot(a&7,T1)^dot(a>>3,T0)) or dot(a>>3,T1):continue
   for chi in (0,1):
    w=0
    for i,(l,P) in enumerate(zip(LL,PP)):
     v=polmul(l,[T0,T1]);v=[x^(n if chi and (P>>j&1) else 0) for j,x in enumerate(v)];w|=sum(x<<(3*j) for j,x in enumerate(v))<<(9*i)
    vals.setdefault(w,[]).append((T0|(T1<<3),chi*n))
  for b in range(1,1<<(2*r)):
   w=C.err(a,b,pts)
   if w in vals:
    for t,k in vals[w]:rows.append((C.prod(a,b,r),t,k))
 for side in range(2):
  for kap in ([1,2,3] if side==0 else [3]):
   aa=[(p if kap&1 else 0)|(p<<3 if kap&2 else 0)] if side==0 else [p,p<<3]
   Y=[C.prod(a,bY,r) for a in aa]
   # raw T at Y is kappa*d (rank1/2), k=0
   Er=[(d if a&7 else 0)|(d<<3 if a>>3 else 0) for a in aa]
   red,_=C.reducer(pure+Y);er,_=C.reducer(Er)
   G=defaultdict(set)
   for x,t,k in rows:G[er(t)|(k<<6)].add(red(x))
   Tp=sorted(set(red(t) for t in T)-{0})
   yield side,kap,{k:sorted(v) for k,v in G.items()},Tp

# generate finite rankone data for rank1 pencils
D={};out=[]
for name,m in mods:
 pts=m[-1];r=len(pts)
 for p,d,LL,L,x,y,sh in rank1cases(m):
  for P,free in Pchoices(L,r,sh):
   key=(name,p,d,LL,tuple(P>>(3*i)&7 for i in range(r)))
   D[key]=1
print('unique cut signatures',len(D),Counter(k[0] for k in D))
with open('cut3.in','w') as f,open('cut3.jsonl','w') as j:
 cases=[]
 for key in sorted(D):
  name,p,d,LL,PP=key;pts=dict(mods)[name][-1]
  for side,kap,G,T in candidates(pts,p,d,LL,PP):cases.append((key,side,kap,G,T))
 print(len(cases),file=f)
 for i,(key,side,kap,G,T) in enumerate(cases):
  print(side,key[1],len(T),*T,len(G),file=f)
  for w,g in sorted(G.items()):print(w,len(g),*g,file=f)
  print(json.dumps({'id':i,'key':key,'side':side,'kap':kap}),file=j)
print('cases',len(cases))
