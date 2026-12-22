"""Recompute the imported scalar normal space and all recorded label-role carriers."""
from pathlib import Path
from itertools import product,combinations
import json
from collections import Counter
import sys
ROOT=Path(__file__).resolve().parent
models=[json.loads(l) for l in (ROOT/'models.jsonl').read_text().splitlines()]
rows=[json.loads(l) for l in (ROOT/'rows.jsonl').read_text().splitlines()]
def echelon(xs):
 b={}
 for x in xs:
  while x:
   k=x.bit_length()-1
   if k in b:x^=b[k]
   else:b[k]=x;break
 return b
def reduce(x,b):
 for k,v in sorted(b.items(),reverse=True):
  if x>>k&1:x^=v
 return x
def wedge(a,b):
 out=0
 for i,j,k in ((1,2,0),(2,0,1),(0,1,2)):
  out|=(((a>>i&1)*(b>>j&1))^((a>>j&1)*(b>>i&1)))<<k
 return out
def eps(c,s):return (s,s<<3,s^(s<<3))[c]
def xor(xs):
 o=0
 for x in xs:o^=x
 return o
def normset(ds,M):
 good=[]
 for v in range(64):
  s=v&7;t=v>>3&7
  if any(d==0 and c!=2 and t or d==1 and t!=s for c,d in enumerate(ds)):continue
  if all(not ((p&((s if l&1 else 0)^(t if l&2 else 0))).bit_count()%2)
         for c in range(3) for l in range(1,len(M[c])) for p in range(1,8) if M[c][l]>>p&1):
   good.append(v)
 return good
def verify_carrier(P,Q,d,ns,M,s,t,cert):
 h=1+(d==2);n1,n2,n=ns
 points=[P,Q][:h];norms=[s,t][:h];ns0=[n1,n2][:h];roles=[]
 for R,a in product(range(1,8),range(1<<h)):
  if all(xor(points[j] for j in range(h) if (a&l)&(1<<j)) in (0,R,S,R^S)
         for l in range(1,1<<h) for S in range(1,8) if M[l]>>S&1):
   roles.append([R,a])
 assert roles==cert[0] and n==cert[1]
 ep=len(roles)+3*n;U=[]
 for j,(R,a) in enumerate(roles):U.append([1<<j if R>>i&1 else 0 for i in range(3)])
 for j in range(n):U.append([1<<(len(roles)+3*j+i) for i in range(3)])
 rows=[]
 for l in range(h):
  inds=[j for j,(R,a) in enumerate(roles) if a>>l&1]+[len(roles)+j for j in range(n) if ns0[l]>>j&1]
  v=[xor(U[j][i] for j in inds) for i in range(3)]
  for i in range(3):
   eq=xor(v[j] for j in range(3) if wedge(points[l],1<<j)>>i&1)
   if norms[l]>>i&1:eq^=1<<ep
   rows.append(eq)
 B=echelon(rows);assert reduce(1<<ep,B)!=0
 reps=[]
 for u,z in cert[2]:
  assert 0<z<1<<len(U)
  for i in range(3):
   lhs=xor(U[j][i] for j in range(len(U)) if z>>j&1)
   assert reduce(lhs^((1<<ep) if u>>i&1 else 0),B)==0
  reps.append(u)
 return reps
ids=sorted({a[-1] for row in rows for sig in row['width_signatures'] for a in sig[3]})
assert len(rows)==66 and len(ids)==24 and sum(len(r['width_signatures']) for r in rows)==149
for i in ids:
 v=models[i];B,W,m,M,cap,rs,_,_,N,*_=v
 P,Qs,ds,ns,_,_=m
 assert B==W==[8,8,6] and normset(ds,M)==N and N[0]==0 and len(N)==2
 s=N[1]&7;t=N[1]>>3&7
 carriers=[];point=[]
 for c in range(3):
  reps=verify_carrier(P,Qs[c],ds[c],ns[c],M[c],s,t,v[15][c])
  carriers.extend(eps(c,u) for u in reps)
  for u,z in v[15][c][2]:
   if z.bit_count()==1 and z.bit_length()-1<len(v[15][c][0]):
    L,role=v[15][c][0][z.bit_length()-1]
    assert L==u;point.append(eps(c,u))
 b=echelon(carriers);z=echelon(v[15][-1])
 assert len(b)==len(z)==len(echelon(point))==3
 assert all(reduce(x,b)==0 for x in z.values())
 D=23+len(echelon([eps(c,s) for c in range(3)]+[eps(c,t) for c in range(2)]))
 dims=[B[c]+1+(ds[c]==2) for c in range(3)];assert D==sum(dims)==27
 print(i,'normal',N,'carrier-rank',len(b),'point carriers',point,'D',D,'sum',sum(dims))
# Compute split pure and normal spaces directly on all full 13-dimensional lifts.
def gen3(Z):
 for xyz in combinations(Z,3):
  cc=[0]*4
  for bits in product(range(2),repeat=3):
   a,b,c=[xyz[i]>>(bits[i]*3)&7 for i in range(3)]
   cc[sum(bits)]^=(a&wedge(b,c)).bit_count()%2
  if any(cc):return True
 return False
def ten(p,x):return sum(x<<(16*i) for i in range(3) if p>>i&1)
def vec(p,h):return sum(p<<(3*i) for i in range(5) if h>>i&1)
def norm(p,x):return sum(wedge(p,x>>(3*i)&7)<<(3*i) for i in range(5))
cnt=Counter()
for l in (ROOT/'first.txt').read_text().splitlines():
 if not l.startswith('witness '):continue
 a=l.split();i=int(a[1]);d=int(a[2]);Z=list(map(int,a[4:4+d]))
 assert a[4+d:8+d]==['maps','0','0','0'] and gen3(Z)
 zs=[0]
 for z in Z:zs += [y^z for y in zs]
 full=[1<<i for i in range(9)]+[z<<9 for z in Z]+([1<<15] if d==3 else [])
 pure=[ten(p,vec(p,h)|(hid<<15)) for p in range(1,8) for h in range(32) if vec(p,h>>3) in zs for hid in range(2 if d==3 else 1)]
 assert len(echelon(pure))==25
 assert len(echelon(norm(p,x) for p in range(1,8) for x in full))==14
 cnt[d]+=1
assert cnt=={3:24,4:36}
print('split form records',sorted(cnt.items()),'all generic rank 3; full pure 25, normal 14')
