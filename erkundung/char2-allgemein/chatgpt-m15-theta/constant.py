from itertools import product, permutations, combinations
from collections import Counter
from functools import lru_cache
def rank(xs):
 b={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return len(b)
def reduce(x,b):
 for k in sorted(b,reverse=True):
  if x>>k&1:x^=b[k]
 return x
def basis(xs):
 b={}
 for x in xs:
  y=reduce(x,b)
  if y:b[y.bit_length()-1]=y
 return b
def dot(x,y):return (x&y).bit_count()%2
def cross(a,b):
 return (((a>>1&1)*(b>>2&1) ^ (a>>2&1)*(b>>1&1)) | (((a>>2&1)*(b&1) ^ (a&1)*(b>>2&1))<<1) | (((a&1)*(b>>1&1) ^ (a>>1&1)*(b&1))<<2))
def apply(a,x):
 return (a[0] if x&1 else 0)^(a[1] if x&2 else 0)^(a[2] if x&4 else 0)
gl3=[tuple(apply(a,x) for x in range(1,8)) for a in product(range(1,8),repeat=3) if rank(a)==3]
# type 0=zero, 1,2,3 rank one (which scalar pair), 4 rank two
def quot(t):
 cols=[];c=0
 for a in t:
  if a==0:cols.append((0,0))
  elif a==4:cols.append((1<<c,1<<(c+1)));c+=2
  else:cols.append(( (1<<c) if a&1 else 0,(1<<c) if a&2 else 0));c+=1
 from functools import reduce as fold
 from operator import xor
 S=basis([fold(xor,(x[0] for x in cols),0),fold(xor,(x[1] for x in cols),0)])
 if len(S)!=2:return None
 piv=set(S);free=[i for i in range(c) if i not in piv]
 def red(x):
  x=reduce(x,S)
  return sum(((x>>i)&1)<<j for j,i in enumerate(free))
 z=[(red(a),red(b)) for a,b in cols]
 if any(rank(x)!=(0 if a==0 else 2 if a==4 else 1) for a,x in zip(t,z)):return None
 return z
def polar(q,a,b):return q[a-1]^q[b-1]^q[(a^b)-1]
def normal(q0,q1):
 # cubic condition Q0(a)=0, Q1(b)=0, Q1(a)+polar(Q0)=0, Q0(b)+polar(Q1)=0
 rows=[];cnt=0
 for a,b in product(range(1,8),repeat=2):
  if a==b:continue
  C=(q0[a-1],q1[b-1],q1[a-1]^polar(q0,a,b),q0[b-1]^polar(q1,a,b))
  n=cross(a,b)
  for y in range(1,32):
   if all(not dot(c,y) for c in C):
    rows.append(sum(y<<(5*i) for i in range(3) if n>>i&1));cnt+=1
 return rank(rows),cnt
# GF4 polar rank evaluated at omega
def mul(x,y):
 return (x if y&1 else 0)^(((x<<1)^(7 if x&2 else 0)) if y&2 else 0)
def rank4(rows):
 rows=[list(r) for r in rows]; n=0
 for i in range(5):
  k=next((k for k in range(n,len(rows)) if rows[k][i]),None)
  if k is None:continue
  rows[n],rows[k]=rows[k],rows[n]
  x=rows[n][i]
  rows[n]=[mul(v,mul(x,x)) for v in rows[n]]
  for k in range(n+1,len(rows)):
   x=rows[k][i]
   rows[k]=[u^mul(x,v) for u,v in zip(rows[k],rows[n])]
  n+=1
 return n
def polarrank(q0,q1):
 return rank4([[((polar(q0,a,b)>>i)&1)^(((polar(q1,a,b)>>i)&1)<<1) for i in range(5)] for a,b in [(1,2),(1,4),(2,4)]])
def pmul(a,b):
 out=0
 while b:
  i=(b&-b).bit_length()-1;out^=a<<i;b&=b-1
 return out
def generic_rank3(q0,q1):
 mat=[[((polar(q0,a,b)>>i)&1)^(((polar(q1,a,b)>>i)&1)<<1) for i in range(5)] for a,b in [(1,2),(1,4),(2,4)]]
 for cs in combinations(range(5),3):
  d=0
  for perm in permutations(cs):
   d^=pmul(pmul(mat[0][perm[0]],mat[1][perm[1]]),mat[2][perm[2]])
  if d:return True
 return False
def square(q):return not any(polar(q,a,b) for a,b in [(1,2),(1,4),(2,4)])
# use group orbits by marking all images, not canon for all 78k
unseen=set(t for t in product(range(5),repeat=7) if sum(0 if x==0 else 2 if x==4 else 1 for x in t)<=7 and 4 in t)
stats=Counter(); survivors=[]
while unseen:
 t=min(unseen)
 orbit={tuple(perm[t[p-1]-1] if 1<=t[p-1]<=3 else t[p-1] for p in a) for a in gl3 for perm in permutations((1,2,3))}
 unseen.difference_update(orbit)
 z=quot(t)
 if z is None:continue
 stats['local']+=1
 q0,q1=zip(*z)
 # independent Q0,Q1 (automatically if rank-two point)
 if not generic_rank3(q0,q1):
  stats['polar below 3']+=1;continue
 if any(square(q) for q in (q0,q1,tuple(a^b for a,b in zip(q0,q1)))):
  stats['square']+=1;continue
 r,cnt=normal(q0,q1);stats['normal-'+str(r)]+=1
 if r==15:survivors.append((t,q0,q1,polarrank(q0,q1)))
print(dict(stats),'survivors',len(survivors))
def tensor(A,B):
 return sum(B<<(30*i) for i in range(6) if A>>i&1)
def right(a,y):
 return sum(y<<(5*i) for i in range(3) if a>>i&1)
@lru_cache(None)
def brent(q0,q1,pstar):
 S=[]
 for a,b in product(range(1,8),repeat=2):
  if a==b:continue
  C=(q0[a-1],q1[b-1],q1[a-1]^polar(q0,a,b),q0[b-1]^polar(q1,a,b))
  for y in range(1,32):
   if all(not dot(c,y) for c in C):
    S.append(tensor(a|(b<<3),right(b,y)|(right(a,y)<<15)))
 for p in range(1,8):
  C0=q0[p-1];C1=q1[p-1]
  # actual Y layout: rho(v)=p*(e+v f); original B=(p f,p e).
  for e,f in product(range(32),repeat=2):
   if not(e or f):continue
   if p==pstar:
    ok=not(dot(C0,e) or dot(C1,f) or dot(C1,e)^dot(C0,f))
   else:ok=not(dot(C0,e) or dot(C1,e) or dot(C0,f) or dot(C1,f))
   if ok:
    B=right(p,f)|(right(p,e)<<15)
    for k in (1,2,3):S.append(tensor((p if k&1 else 0)|(p<<3 if k&2 else 0),B))
 B=basis(S)
 return len(B),sum(reduce(tensor(1<<p,1<<j)^tensor(1<<(p+3),1<<(j+15)),B)==0 for p in range(3) for j in range(15))
cnt=Counter()
for t,a,b,_ in survivors:
 for i,r in enumerate(t):
  if r==4:cnt[brent(a,b,i+1)]+=1
print('universal Brent with one extra point',cnt)
def upper(q,a,b):
 out=0
 for i in range(3):
  if a>>i&1 and b>>i&1:out^=q[(1<<i)-1]
  for j in range(i+1,3):
   if a>>i&1 and b>>j&1:out^=polar(q,1<<i,1<<j)
 return out
@lru_cache(None)
def normal17(q0,q1):
 rows=[]
 for a,b in product(range(1,8),repeat=2):
  if a==b:continue
  C=(q0[a-1],q1[b-1],q1[a-1]^polar(q0,a,b),q0[b-1]^polar(q1,a,b))
  n=cross(a,b)
  for y in range(1,32):
   if all(not dot(c,y) for c in C):
    r=sum(y<<(5*i) for i in range(3) if n>>i&1)
    r|=dot(upper(q0,b,a),y)<<15
    r|=dot(upper(q1,a,b),y)<<16
    rows.append(r)
 return rank(rows)
print('extended normal ranks',dict(Counter(normal17(a,b) for _,a,b,_ in survivors)))
@lru_cache(None)
def directfilter(q0,q1,pstar):
 R=rank(q0+q1)
 if R!=5:return None
 # quotient representatives modulo L_pstar
 a=next(x for x in range(32) if dot(q0[pstar-1],x)==0 and dot(q1[pstar-1],x)==1)
 b=next(x for x in range(32) if dot(q0[pstar-1],x)==1 and dot(q1[pstar-1],x)==0)
 solve={}
 for x in range(32):
  key=tuple(dot(q,x) for pair in zip(q0,q1) for q in pair)
  solve[key]=x
 assert len(solve)==32
 rows=[]
 detail=[]
 for p0,p1 in product(range(1,8),repeat=2):
  if p0==p1:continue
  C=(q0[p0-1],q1[p1-1],q1[p0-1]^polar(q0,p0,p1),q0[p1-1]^polar(q1,p0,p1))
  n=cross(p0,p1)
  for y in range(1,32):
   if any(dot(c,y) for c in C):continue
   r0=dot(polar(q0,p0,p1),y);r1=dot(polar(q1,p0,p1),y)
   labels=[]
   for p,extra in ((p0,a*r0),(p1,b*r1),(p0^p1,(a^b)*(r0^r1))):
    vals=[(y if i==p else 0)^(extra if i==pstar else 0) for i in range(1,8)]
    key=tuple(dot(q,x) for pair,x in zip(zip(q0,q1),vals) for q in pair)
    if key not in solve:break
    shift=solve[key];labels.append([x^shift for x in vals])
   else:
    # labels at other points must be in distinct color summands
    if any(rank([l[i-1] for l in labels])!=sum(l[i-1]!=0 for l in labels) for i in range(1,8) if i!=pstar):continue
    r=sum(y<<(5*i) for i in range(3) if n>>i&1)
    r|=dot(upper(q0,p1,p0),y)<<15
    r|=dot(upper(q1,p0,p1),y)<<16
    rows.append(r);detail.append((r,labels))
 return rank(rows),len(rows),detail
fc=Counter()
for t,a,b,_ in survivors:
 if normal17(a,b)<17:continue
 for i,r in enumerate(t):
  if r!=4:continue
  if brent(a,b,i+1)[1]!=45:continue
  x=directfilter(a,b,i+1)
  fc['I>0' if x is None else str(x[0])]+=1
print('pointwise color independence (I=0)',dict(fc))
def bits(m):
 while m:
  k=(m&-m).bit_length()-1;yield k;m&=m-1
from functools import lru_cache
@lru_cache(None)
def add(S,v):
 return S if S>>v&1 else S|sum(1<<(x^v) for x in bits(S))
@lru_cache(None)
def direct(S):
 a,b,c=S
 if (a&b)!=1:return False
 d=sum(1<<(x^y) for x in bits(a) for y in bits(b))
 return (d&c)==1
def local_search(detail,p):
 d=[(r,tuple(l[p-1] for l in labels)) for r,labels in detail]
 @lru_cache(None)
 def rec(S):
  inside=[];possible=[]
  for r,L in d:
   T=tuple(add(s,v) for s,v in zip(S,L))
   if T==S:inside.append(r)
   elif direct(T):possible.append((r,T))
  B=basis(inside)
  if len(B)==17:return True
  if rank(inside+[r for r,_ in possible])<17:return False
  # choose one nonzero coordinate function on quotient by current normal span
  q=[(reduce(r,B),T) for r,T in possible]
  seq=[set(T for r,T in q if r>>i&1) for i in range(17)]
  seq=[t for t in seq if t]
  return any(rec(T) for T in sorted(min(seq,key=len)))
 ans=rec((1,1,1))
 return ans,rec.cache_info().currsize
lc=Counter(); maxstates=0
for t,a,b,_ in survivors:
 if normal17(a,b)<17:continue
 for i,r in enumerate(t):
  if r!=4:continue
  if brent(a,b,i+1)[1]!=45:continue
  x=directfilter(a,b,i+1)
  if x is None:continue
  for p in range(1,8):
   if p==i+1:continue
   ok,states=local_search(x[2],p);maxstates=max(maxstates,states)
   if not ok:lc['fails at one point']+=1;break
  else:lc['passes all local']+=1
print('simultaneous local color subspaces (separately each point)',dict(lc),'largest search',maxstates)
def global_search(detail,pstar,limit=300):
 pts=[p for p in range(1,8) if p!=pstar]
 d=[(r,tuple(l[p-1] for p in pts for l in labels)) for r,labels in detail]
 d=list(dict.fromkeys(d))
 class TooLarge(Exception):pass
 count=0
 @lru_cache(None)
 def rec(S):
  nonlocal count
  count+=1
  if count>limit:raise TooLarge
  inside=[];possible=[]
  for r,L in d:
   T=tuple(add(s,v) for s,v in zip(S,L))
   if T==S:inside.append(r)
   elif all(direct(T[i:i+3]) for i in range(0,len(T),3)):possible.append((r,T))
  B=basis(inside)
  if len(B)==17:return True
  if rank(inside+[r for r,_ in possible])<17:return False
  q=[(reduce(r,B),T) for r,T in possible]
  seq=[set(T for r,T in q if r>>i&1) for i in range(17)]
  seq=[t for t in seq if t]
  return any(rec(T) for T in sorted(min(seq,key=len)))
 try:ans=rec((1,)*(len(pts)*3))
 except TooLarge:ans=None
 return ans,count
gc=Counter();maxstates=0;registry=[]
for t,a,b,_ in survivors:
 if normal17(a,b)<17:continue
 for i,r in enumerate(t):
  if r!=4:continue
  if brent(a,b,i+1)[1]!=45:continue
  x=directfilter(a,b,i+1)
  if x is None:registry.append((t,i+1,'I>0'));continue
  ok,states=global_search(x[2],i+1);maxstates=max(maxstates,states);gc[str(ok)]+=1;registry.append((t,i+1,str(ok)))
print('same candidates across all ordinary points (I=0; capped)',dict(gc),'largest search',maxstates)

for rec in registry:print('mark', *rec)
