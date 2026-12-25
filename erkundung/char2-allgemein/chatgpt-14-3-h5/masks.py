from itertools import product, permutations
from collections import Counter,defaultdict
from functools import lru_cache
import json
from pathlib import Path
def basis(vs):
 B={}
 for v in vs:
  while v:
   p=v.bit_length()-1
   if p not in B:B[p]=v;break
   v^=B[p]
 return B
def rank(vs):return len(basis(vs))
def xor(vs):
 a=0
 for v in vs:a^=v
 return a
def tensor(p,r,d=2):return sum(r<<(d*i) for i in range(3) if p>>i&1)
def trip(v,p):return next((r for r in range(4) if tensor(p,r)==v),None)
def maskbit(p,l):return 1<<(3*(p-1)+l-1)
def lab(a,c,e):
 a0=a&1;a1=(a>>1)&1;b=a>>2;ac=(a0,a1,a0^a1)[c]
 return ac^(b if e[c]==1 else 2*b if e[c]==2 else 0)
TYPES=[(0,0),(1,0),(0,1),(1,1),(1,2)]
def loc(P,Q,e):
 # actual independent local labels; e=1 is collision, generator at P
 return (P,Q) if e==2 else (P,)
@lru_cache(None)
def local(Ps,ts,b,w):
 d=b-w
 n=len(Ps)
 full=sum(maskbit(p,l) for p in range(1,8) for l in range(1,1<<n))
 if d>1:return (full,)
 out=set()
 for extras in ((),) if d==0 else ((r,) for r in range(1,8)):
  pts=extras+Ps; N=1<<len(pts)
  G={a:xor(tensor(p,t) for i,(p,t) in enumerate(zip(Ps,ts)) if a>>(i+d)&1) for a in range(1,N)}
  def bit(p,a):return 1<<((N-1)*(p-1)+a-1)
  initL=sum(bit(R,a) for R in range(1,8) for a in range(1,N) if a>>d and trip(G[a],R)!=None)
  initD=sum(1<<a for a in range(1,N) if G[a]==0)
  roles=set()
  for aj,R in product(range(N),range(1,8)):
   F={a:xor(p for i,p in enumerate(pts) if (a&aj)>>i&1) for a in range(1,N)}
   roles.add((sum(bit(p,a) for p in range(1,8) for a in range(1,N) if a>>d and F[a] in (0,p,R,p^R)),sum(1<<a for a in range(1,N) if F[a] in (0,R))))
  states={(initL,initD)}
  for j in range(w):
   ss={(ll&l,dd&z) for ll,dd in states for l,z in roles}
   if ss==states:break
   states=ss
  for L,D in states:
   if D:continue
   out.add(sum(maskbit(R,a) for R in range(1,8) for a in range(1,1<<n) if any(L&bit(R,(a<<d)|k) for k in range(1<<d))))
 return tuple(sorted(out))
def allmodes(u):
 if u==0:
  for Q in (1,2):
   for e in ((1,2,0),(2,2,0)):
    if e[0]==1 and Q==1:continue
    yield 1,(Q,Q,0),e
 else:
  for P in (1,4):
   for e in product(range(3),repeat=3):
    if len(set(tuple(lab(a,c,e) for c in range(3)) for a in range(8)))!=8:continue
    # a singleton at a native simple label is forbidden
    good=True
    for a in range(1,8):
     v=[(c,lab(a,c,e)) for c in range(3) if lab(a,c,e)]
     if len(v)==1 and (v[0][1]!=3 or P==v[0][0]+1):good=False
    if good:yield P,(1,2,3),e
def gen(u,P,Q,e):
 d=[1+(v==2) for v in e]
 Pss=[loc(P,Q[c],e[c]) for c in range(3)]
 b0=24;O=17+u;K=14
 for b in product(range(5,15),repeat=3):
  if sum(b)!=b0:continue
  # class direction b from extra Ω, Y missing color at u0 cost one
  req=[17+(u==1)-(u==0 and c==2) for c in range(3)]
  # u1 actual class dim 18, but b coordinate retained => >=17 for each c, see §2 N3: 16 at m13 for u1, so at14 17 not18
  if u:req=[17]*3
  for w in product(*[range(max(1,(r+bb+2)//3-dd),bb+1) for r,bb,dd in zip(req,b,d)]):
   if sum(w)<14:continue
   for ts in product(*[TYPES if dd==2 else [(0,),(1,)] for dd in d]):
    if any(e[c]==1 and P!=Q[c] and ts[c]!=(0,) for c in range(3)):continue
    t=tuple(rank(z) for z in ts)
    if any(3*(ww+tt)-bb<r for ww,tt,bb,r in zip(w,t,b,req)):continue
    yield b,w,ts,t
def compute(u,P,Q,e):
 # keys carry true defect bits and right quotient at each color
 keys=[]
 for p,q in permutations(range(1,8),2):
  l=(p,q,p^q)
  for a in range(1,8):
   labs=tuple(lab(a,c,e) for c in range(3))
   if sum(bool(x) for x in labs)==1:continue # actual simple forbidden
   keys.append((l,a,labs))
 N=len(keys);full=(1<<N)-1
 slots=[[0]*21 for c in range(3)]
 for i,(l,a,ls) in enumerate(keys):
  for c in range(3):
   if ls[c]:slots[c][3*(l[c]-1)+ls[c]-1]|=1<<i
 @lru_cache(None)
 def km(c,m):return full^xor([])^__import__('functools').reduce(int.__or__,(slots[c][i] for i in range(21) if not m>>i&1),0)
 @lru_cache(None)
 def trans(ts):
  vals={}
  for i,(l,a,ls) in enumerate(keys):
   rr=[];cross=[]
   for c in range(3):
    vals0=ts[c]; a_c=(a&1,(a>>1)&1,(a&1)^((a>>1)&1))[c];b=a>>2
    r=vals0[0];z=vals0[1] if e[c]==2 else r if e[c]==1 else 0
    G=tensor(P,r if a_c else 0)^tensor(Q[c],z if b else 0)
    v=trip(G,l[c])
    if v is None:break
    rr.append(v)
    # corrected raw n_c from N3 §1; missing-color b bit retained
    n=tensor((l[1],l[0],l[1])[c],v)^tensor(P,r if ((a>>1)&1 if c!=1 else a&1) else 0)
    n^=tensor((Q[1],Q[0],Q[1])[c],z if b else 0)
    # for c2 missing, z2 not in W_hat; keep b independently, omit shift
    cross.append((n<<1)| (b if u or c==2 else 0))
   else:vals[i]=tuple(cross)
  return vals
 @lru_cache(None)
 def metrics(ts,m):
  vals=trans(ts);by=defaultdict(list);ids=[]
  while m:
   s=m&-m;i=s.bit_length()-1;ids.append(i);m^=s
   by[keys[i][0]].append(keys[i][1])
  return sum(rank(a) for a in by.values()),tuple(rank(vals[i][c] for i in ids) for c in range(3))
 for b,w,ts,t in gen(u,P,Q,e):
  vals=trans(ts);pm=sum(1<<i for i in vals)
  # total full cross quotient rank at least O - (3w-beta) (u=1 includes b actual class; u0 missing b included)
  mu=tuple(max(0,17+u+bb-3*ww) for bb,ww in zip(b,w))
  capmin=17+u-(11 if b==w else 14)
  vv={pm}
  for c in range(3):
   ms=local(loc(P,Q[c],e[c]),ts[c],b[c],w[c])
   if e[c]==1: ms=tuple(m for m in ms if m&maskbit(Q[c],1))
   sub={pm&km(c,m) for m in ms}
   vv={a&k for a in vv for k in sub if a&k}
  for a in vv:
   if u and not any(a>>i&1 and l==Q and z==4 for i,(l,z,_) in enumerate(keys)):continue
   cap,rr=metrics(ts,a)
   if cap>=capmin and all(v>=z for v,z in zip(rr,mu)):
    yield b,w,ts,t,a,cap
if __name__=='__main__':
 for u in (0,1):
  with open(f'masks-{u}.jsonl','w') as f:
   for P,Q,e in allmodes(u):
    v=list(compute(u,P,Q,e))
    print(u,P,Q,e,len(v),len(set((b,w,ts,t) for b,w,ts,t,a,cap in v)),Counter(b for b,w,ts,t,a,cap in v),flush=True)
    for b,w,ts,t,a,cap in sorted(v):
     f.write(json.dumps([u,P,Q,e,b,w,ts,t,hex(a),cap],separators=(',',':'))+'\n')
