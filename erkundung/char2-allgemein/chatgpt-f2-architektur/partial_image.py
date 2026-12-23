# Partial c=1, b=2 binary lift test; exhaustive image spaces of dimensions <=4.
from collections import Counter, defaultdict
from itertools import product
from functools import reduce
from operator import xor
def rank(xs):
 B={}
 for v in xs:
  while v:
   i=v.bit_length()-1
   if i not in B:B[i]=v;break
   v^=B[i]
 return len(B)
mon=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
slots=[(i,a,b) for i in range(2) for a,b in mon if i!=0 or a!=0]
assert len(slots)==9
def ev(q,x,y):
 return reduce(xor,(1<<i for j,(i,a,b) in enumerate(slots) if q>>j&1 and x>>a&1 and y>>b&1),0)
def coeff(q,i,a,b):
 k=(i,a,b)
 return int(k in slots and bool(q>>slots.index(k)&1))
def mix(q):return coeff(q,0,0,2)^coeff(q,1,1,2)
W=[[] for _ in range(8)]
for q in range(512):
 bad=[]
 for p in range(1,8):
  if ev(q,p,p) not in (0,p&3):bad.append(p)
 if not bad:W[0].append(q)
 if len(bad)<=1:
  for p in range(1,8):
   if not bad or bad[0]==p:W[p].append(q)
assert list(map(len,W))==[2,4,4,4,8,4,4,4]
wall=W[0][1]
def perp(a):return [p for p in range(1,8) if (p&a).bit_count()%2==0]
def local(a,b,q):
 A,B,M=ev(q,a,a),ev(q,b,b),ev(q,a,b)^ev(q,b,a)
 out=[(u,v,(b&3 if u else 0)^ev(q,b,a)) for u,v in product(range(2),repeat=2) if A==(a&3 if u else 0) and B==(b&3 if v else 0) and M==((a&3 if v else 0)^(b&3 if u else 0))]
 assert len(out)<=1
 return out
tab={}
for N in range(1,8):
 a,b=perp(N)[:2]
 tab[N]=[local(a,b,q) for q in range(512)]
def sums(Q):
 v=[0]
 for q in Q:v += [q^x for x in v]
 return v
def aug(Q):
 n=len(Q);q=sums(Q)
 return rank((t[2]<<(3*n))^reduce(xor,(N<<(3*j) for j in range(n) if h>>j&1),0) for N in range(1,8) for h,k in enumerate(q) for t in tab[N][k])
allhits=[];stats=defaultdict(Counter)
for e in [0,1]:
 choices=[]
 for p in range(1,8):
  reps=sorted({min(q,q^wall) for q in W[p]}-{0})
  assert len(reps) in (1,3)
  c=[[]]
  for x in reps:
   c.append([x])
   if not e:c.append([x^wall])
  if len(reps)==3:
   assert reps[0]^reps[1]==reps[2]
   c.extend([reps[0]^(i*wall),reps[1]^(j*wall)] for i,j in product(range(1 if e else 2),repeat=2))
  choices.append(c)
 def rec(i,Q):
  if i==7:
   st=stats[e,len(Q)];st['total']+=1
   if not any(map(mix,Q)):return
   st['mixed']+=1
   r=aug(Q);st[f'r{r}']+=1
   if r==3*len(Q)+2:allhits.append(tuple(Q))
   return
  for c in choices[i]:
   if len(Q)+len(c)<=4:rec(i+1,Q+c)
 rec(0,[wall] if e else [])
print("point spaces",list(map(len,W)),"wall",wall)
for key,st in sorted(stats.items()):print(key,dict(sorted(st.items())))
def pure(a,b,x,y,m):
 # alpha columns a,b; right factor rows y,x (R is the swapped original evaluation)
 u=a|(b<<3);v=y|(x<<m)
 return reduce(xor,(v<<(2*m*i) for i in range(6) if u>>i&1),0)
def allowed(Q,n):
 Q=list(Q)+[0]*(n-len(Q));q=sums(Q);m=3*n+1
 def val(p,h,t):return (t<<(3*n))|reduce(xor,(p<<(3*i) for i in range(n) if h>>i&1),0)
 prs=[];constraints=[]
 def con(a,b):return reduce(xor,(b<<(m*i) for i in range(3) if a>>i&1),0)
 for p in range(1,8):
  v=[val(p,h,t) for h in range(1<<n) for t in range(2) if ev(q[h],p,p)==(p&3 if t else 0)]
  for c,x,y in product(range(1,4),v,v):prs.append(pure(p if c&1 else 0,p if c&2 else 0,x,y,m))
  constraints.extend(con(l,x) for l,x in product(perp(p),v))
 for a,b in product(range(1,8),repeat=2):
  if a==b:continue
  for h,qs in enumerate(q):
   for u,v,_ in local(a,b,qs):
    x,y=val(a,h,u),val(b,h,v)
    prs.append(pure(a,b,x,y,m))
    constraints.extend(con(l,x) for l in perp(a))
    constraints.extend(con(l,y) for l in perp(b))
    constraints.append(con(a&-a,x)^con(b&-b,y))
 T=[(1<<(i*2*m+j))^(1<<((i+3)*2*m+m+j)) for i in range(3) for j in range(m)]
 r=rank(prs)
 return r,rank(prs+T)-r,3*m-rank(constraints)
for n in [3,4]:
 eligible=[q for q in allhits if len(q)<=n]
 hist=Counter(allowed(q,n) for q in eligible)
 print("n",n,"images with full augmented rank",len(eligible),"allowed product span / missing targets / common transporters",sorted(hist.items()))
 assert len(eligible)==(4 if n==3 else 138)
 assert hist=={(87 if n==3 else 114,0,n):len(eligible)}
 if n==3:print("n3 four image bases",eligible)
# Extra check for the four tight n=3 images: actual Omega class basis and endpoint budget.
from itertools import combinations
def omega_options(Q,n):
 Q=list(Q)+[0]*(n-len(Q));q=sums(Q);m=3*n+1
 def val(p,h,t):return (t<<(3*n))|reduce(xor,(p<<(3*i) for i in range(n) if h>>i&1),0)
 def end(p,v):return reduce(xor,(v<<(m*i) for i in range(3) if p>>i&1),0)
 out=[]
 for N in range(1,8):
  a,b=perp(N)[:2]
  for h,qs in enumerate(q):
   if not h:continue
   for u,v,ell in local(a,b,qs):
    x,y=val(a,h,u),val(b,h,v)
    E=(end(a,x),end(b,y),end(a^b,x^y))
    K=end(b,x)
    row=(ell<<(3*n))^reduce(xor,(N<<(3*j) for j in range(n) if h>>j&1),0)
    out.append((E,K,row))
 return out
for Q in [q for q in allhits if len(q)==3]:
 O=omega_options(Q,3);ct=Counter()
 for I in combinations(O,11):
  if rank(t[2] for t in I)!=11:continue
  E=[e for t in I for e in t[0]]
  er=rank(E);cr=rank(E+[t[1] for t in I])-er
  ct[er,cr]+=1
 print("n3 actual omega endpoints",Q,len(O),sorted(ct.items()))
def colorable(O):
 # Endpoints assigned 3 disjoint color spans. Fundamental circuits identify the
 # finest direct-sum partition of the endpoint vector matroid.
 E=[v for t in O for v in t[0]]
 B={};parent=list(range(len(E)))
 def root(i):
  while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
  return i
 def merge(a,b):
  a,b=root(a),root(b)
  if a!=b:parent[b]=a
 for i,v in enumerate(E):
  mask=1<<i
  while v:
   p=v.bit_length()-1
   if p not in B:B[p]=(v,mask);break
   x,y=B[p];v^=x;mask^=y
  if not v:
   for j in range(len(E)):
    if mask>>j&1:merge(i,j)
 edges={}
 for k in range(len(O)):
  a,b,c=(root(3*k+j) for j in range(3))
  if len({a,b,c})<3:return False,len({root(i) for i in range(len(E))})
  for x,y in [(a,b),(a,c),(b,c)]:
   edges.setdefault(x,set()).add(y);edges.setdefault(y,set()).add(x)
 # exact graph coloring with first component fixed
 def search(col):
  if len(col)==len(edges):return True
  u=max((u for u in edges if u not in col),key=lambda u:(sum(v in col for v in edges[u]),len(edges[u])))
  used={col[v] for v in edges[u] if v in col}
  return any(search(dict(col,**{} ) | {u:c}) for c in range(3) if c not in used)
 return search({}),len(edges)
for Q in [q for q in allhits if len(q)==3]:
 O=omega_options(Q,3);ct=Counter()
 for I in combinations(O,11):
  if rank(t[2] for t in I)!=11:continue
  ct[colorable(I)]+=1
 print("n3 color test",Q,sorted(ct.items()))
 assert sum(ct.values())==81 and all(not k[0] for k in ct)
# Optional further test input for 13.2. The exploratory color4.cpp search was interrupted in the first case.
with open('options4.txt','w') as f:
 for q in allhits:
  O=omega_options(q,4)
  f.write(' '.join(map(str,[len(q),*q,len(O)]))+'\n')
  for E,K,row in O:f.write(' '.join(map(str,[*E,K,row]))+'\n')
