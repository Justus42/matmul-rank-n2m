import sys,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rest import *
from defect import coeff
from functools import lru_cache
@lru_cache(maxsize=100000)
def choose_sub(V,s):
 return tuple(bas(XOR(V[j]for j in range(len(V))if x>>j&1)for x in L)for d in range(max(0,len(V)-s),len(V)+1)for L in spaces(len(V),d))
# actual raw inactive candidates (p,q, same nu; all 4 kernel lifts). 15-bit image plus raw kernel bit.
CAND=tuple((p,q,tn(p,nu,5)|(a<<15),tn(q,nu,5)|(b<<15),nu)for p,q in pairs for nu in range(1,32)for a,b in itertools.product(range(2),repeat=2))

RIGHTS=tuple(sorted({x for p,q,x,y,v in CAND for x in (x,y,x^y)}))
@lru_cache(maxsize=1000)
def candidates(U):return tuple(t for t in CAND if not U or (not red(t[2]&32767,U)and not red(t[3]&32767,U)))
def check_map(G,Q,E,B,w,stat,U=()):
 # G = complete observed raw pure groups, Q = chosen observed inactive subspaces. E missing raw dimensions per color-point.
 J0={};d=16
 def add(x,y):
  while x:
   i=x.bit_length()-1
   if i in J0:x^=J0[i][0];y^=J0[i][1]
   else:J0[i]=(x,y);return True
  return y==0
 def delta(c,p,x):
  v=coeff(p,x,5);return (v if c!=1 else 0)|((v if c!=0 else 0)<<5)
 for i,V in enumerate(Q):
  for x in V:
   if not add(x,delta(i//7,i%7+1,x)):stat['partial-D']+=1;return False
 def redmap(x):
  y=0
  for i in sorted(J0,reverse=True):
   if x>>i&1:x^=J0[i][0];y^=J0[i][1]
  return x,y
 # Each group's other pure slots forbid repeated raw right (f1).
 occ={x:i for i,V in enumerate(G)for x in vals(V)if x}
 cg=tuple(sum(len(G[c*7+p])for p in range(7))for c in range(3));WR=tuple(bas(x for V in G[7*c:7*c+7]for x in V)for c in range(3));
 mp={x:redmap(x)for x in RIGHTS}
 # actual candidate union, check pair's compatibility with the same partial map.
 A=[[]for _ in range(21)];pairs0=[];gr=[]
 for p,q,x,y,v in candidates(U):
  z=x^y;i,j,l=p-1,7+q-1,14+(p^q)-1
  if any(occ.get(u,t)!=t for t,u in ((i,x),(j,y),(l,z))):continue
  # Adding pure value to each group must be possible with actual per-color ranks.
  if any((cg[c]>=B[c]and red(u,G[t]))or(len(WR[c])>=w[c]and red(u,WR[c]))for c,(t,u)in enumerate(((i,x),(j,y),(l,z)))):continue
  rx,dx=mp[x];ry,dy=mp[y];dx^=v;dy^=v<<5
  if (not rx and dx)or(not ry and dy)or(rx==ry and dx!=dy):continue
  for t,u in ((i,x),(j,y),(l,z)):A[t].append(u)
  gr.append((x<<(d*i))|(y<<(d*j))|(z<<(d*l)))
 A=tuple(bas(V)for V in A)
 if any(any(red(x,A[i])for x in V)for i,V in enumerate(Q)):stat['i8-cover']+=1;return False
 es=tuple(sum(E[i]for i in range(7*c,7*c+7))for c in range(3))
 if any(sum(len(V)for V in A[7*c:7*c+7])<B[c]-es[c]for c in range(3)):stat['i8-color']+=1;return False
 if rank(x for V in A for x in V)<14-(sum(E)-2):stat['i8-width']+=1;return False
 if rank(gr)<8:stat['i8-group']+=1;return False
 return True

@lru_cache(maxsize=10000)
def possible(PG,patterns,B,w,U=()):
 G=tuple(bas(x for p,x in PG[c]if p==i)for c in range(3)for i in range(1,8));stat=Counter();seen=set();cnt=0
 for pat in patterns:
  E=[0]*21
  for c,p in pat:E[7*c+p-1]+=1
  E=tuple(E)
  if E in seen:continue
  seen.add(E)
  # only consider local inactive subspaces containing all but assigned missing slots.
  L=[choose_sub(V,E[i])for i,V in enumerate(G)]
  for Q in itertools.product(*L):
   cnt+=1
   if cnt>2000:return 'limit',dict(stat),cnt
   if check_map(G,Q,E,B,w,stat,U):return 'pass',dict(stat),cnt
 return 'out',dict(stat),cnt
