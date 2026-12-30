"""Independent root-envelope construction, only the necessary local conditions.
No C++ options, no DP, no search tree."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from audit12 import *
from functools import lru_cache

ALL=subspaces(set(range(32)))
MASKS=[sum(1<<v for v in s)for s in ALL]
BAS={m:basis(v for v in range(1,32)if m>>v&1)for m in MASKS}
DIM={m:len(b)for m,b in BAS.items()}
@lru_cache(None)
def add(m,v):
 return m if m>>v&1 else m|sum(1<<(x^v)for x in range(32)if m>>x&1)
@lru_cache(None)
def join(m,h):
 for v in BAS[h]:m=add(m,v)
 return m

def main(name):
 z=read('data/'+name);i,ix,jx,k,n,b,g,MP,F,I,EC,YY,VV,td,mu,block=z;assert not k
 fs=[F[s%3][s//3] for s in range(21)]
 # All constant values in the symbolic forced span by Gaussian elimination of nonconstant coefficients.
 def forced(L,f):
  Q={};values=[]
  for row in f:
   a=tuple(rem(v,L)for v in row)
   variable=sum((v>>1)<<(n*j)for j,v in enumerate(a));v=bits(x&1 for x in a)
   while variable:
    h=variable.bit_length()-1
    if h not in Q:Q[h]=(variable,v);break
    x,y=Q[h];variable^=x;v^=y
   if not variable:values.append(v)
  return sum(1<<x for x in span(basis(values)))
 @lru_cache(200000)
 def check(s):
  common=(1<<32)-1
  for P in range(7):
   a,d,c=s[3*P:3*P+3];j=join(join(a,d),c)
   if DIM[a]+DIM[d]+DIM[c]!=DIM[j]:return False
   common&=j
  if common!=1:return False
  for c in range(3):
   dd=sum(DIM[s[3*P+c]]for P in range(7))
   if dd>b[c] or dd-rank(tensor(P+1,v,5)for P in range(7)for v in BAS[s[3*P+c]])>g[c]:return False
  return True
 possible=[];counts=[];stats=Counter()
 for slot in range(21):
  c,P=slot%3,slot//3+1
  slack=2*b[c]-3*g[c]+3*td[c]+sum((p,q,p^q)[c]==0 for (p,q),_,_ in YY)-17
  pos=0;ct=0
  for h in MASKS:
   if h&~MP[P-1] or DIM[h]>b[c]:continue
   eqs=[reduce(xor,(f[j]for j in range(5)if w>>j&1),0)for w in null(BAS[h],5)for f in fs[slot]]
   L=basis(eqs)
   if 1 in L:continue
   for m in ((v for v in range(1,32)if h>>v&1) if any(mu[c][P-1]) else [0]):
    A=basis((*L,*(v^((m>>j)&1)for j,v in enumerate(mu[c][P-1]))))
    if 1 in A:continue
    state=list(forced(A,f)for f in fs)
    assert not state[slot]&~h
    state[slot]=h
    if not check(tuple(state)):continue
    inactive=[]
    for p,q,v in I:
     pp=(p,q,p^q)
     if pp[c]!=P or not h>>v&1:continue
     S=state.copy()
     for d,r in enumerate(pp):S[3*(r-1)+d]=add(S[3*(r-1)+d],v)
     if check(tuple(S)):inactive.append(proj(P,m,tensor((q,p,q)[c],v,5)))
    R=basis(inactive)
    syms=[]
    for bl in block[c]:
     f=tuple(rem(v,A)for v in bl[P-1])
     syms.append(sum(rem(proj(P,m,bits(v>>j&1 for v in f)),R)<<(15*j)for j in range(n+1)))
    r=min(rank(syms),rank((v>>(15*j))&32767 for v in syms for j in range(n+1)))
    if 2*(DIM[h]-bool(m))-len(R)-r<=slack:pos|=h;ct+=1
  possible.append(pos);counts.append(ct)
 Q=basis([tensor(P+1,tensor(P+1,v,5),15)for P in range(7)for c in range(3)for v in range(1,32)if possible[3*P+c]>>v&1]+[tensor(q,tensor(p,v,5),15)for p,q,v in I if all(possible[3*(P-1)+c]>>v&1 for c,P in enumerate((p,q,p^q)))])
 S=basis((*Q,*(bits(x>>j&1 for x in f)for f in EC for j in range(n+1))))
 T=basis(tensor(p,tensor(P,v,5),15)for p in (1,2,4)for P in range(1,8)for v in BAS[MP[P-1]])
 normals=[u for u in null(S,45)if any(dot(u,w)for w in T)]
 assert len(T)==42 and len(S)<len(T) and normals
 lam=normals[0]
 assert all(not dot(lam,v)for v in S) and any(dot(lam,v)for v in T)
 print(name,'counts',*counts,'pot',len(Q),'coeffspan',len(S),'normal',lam,'mask',*possible,flush=True)
if __name__=='__main__':
 for name in sys.argv[1:]:main(name)
