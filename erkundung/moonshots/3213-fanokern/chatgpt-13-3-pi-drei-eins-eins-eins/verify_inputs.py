"""Independent checks for the imported 20 models and their forced carrier witnesses."""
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
 for v in range(512):
  s=v&7;t0=v>>3&7;t1=v>>6&7;ts=(t0,t1,t0^t1)
  if any(d==0 and ts[c] or d==1 and ts[c]!=s for c,d in enumerate(ds)):continue
  if all(not ((p&((s if l&1 else 0)^(ts[c] if l&2 else 0))).bit_count()%2)
         for c in range(3) for l in range(1,len(M[c])) for p in range(1,8) if M[c][l]>>p&1):
   good.append(v)
 return good
def verify_carrier(P,Q,d,ns,M,s,t,cert):
 h=1+(d==2);n1,n2,n=ns
 points=[P,Q][:h];norms=[s,t][:h];ns0=[n1,n2][:h]
 roles=[]
 for R,a in product(range(1,8),range(1<<h)):
  if all(xor(points[j] for j in range(h) if (a&l)&(1<<j)) in (0,R,S,R^S)
         for l in range(1,1<<h) for S in range(1,8) if M[l]>>S&1):
   roles.append([R,a])
 assert roles==cert[0] and n==cert[1]
 # Formal variables scalar role sums, arbitrary new A-values, and scalar epsilon.
 ep=len(roles)+3*n
 U=[]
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
 B=echelon(rows)
 assert reduce(1<<ep,B)!=0 # epsilon need not vanish
 reps=[]
 for u,z in cert[2]:
  assert 0<z<1<<len(U)
  for i in range(3):
   lhs=xor(U[j][i] for j in range(len(U)) if z>>j&1)
   assert reduce(lhs^((1<<ep) if u>>i&1 else 0),B)==0
  reps.append(u)
 return reps
assert len(rows)==5 and len(models)==20
assert {row['side'][0] for row in rows}=={1}
assert all(row['kappa0']==9 and (row['j'],row['D']) in [(12,21),(13,22)] for row in rows)
assert sum(len(row['width_signatures']) for row in rows)==8
assert {a[-1] for row in rows for sig in row['width_signatures'] for a in sig[3]}==set(range(20))
counts=Counter()
for i,v in enumerate(models):
 B,W,m,M,cap,rs,_,_,N,*_=v
 P,Qs,ds,ns,_,_=m
 assert B==W and sum(B)==22 and cap==8
 assert normset(ds,M)==N and N[0]==0 and len(N)==2
 s=N[1]&7;t0=N[1]>>3&7;t1=N[1]>>6&7;ts=[t0,t1,t0^t1]
 carriers=[]
 for c in range(3):
  reps=verify_carrier(P,Qs[c],ds[c],ns[c],M[c],s,ts[c],v[15][c])
  carriers.extend(eps(c,u) for u in reps)
 b=echelon(carriers);z=echelon(v[15][-1])
 assert len(b)==len(z)==2
 assert all(reduce(x,b)==0 for x in z.values())
 D=23+len(echelon(eps(c,u) for c in range(3) for u in [s,ts[c]]))
 dims=[B[c]+1+(ds[c]==2) for c in range(3)]
 assert D<=sum(dims)
 print(i,'normal',N,'carrier-rank',len(b),'Dmin',D,'sum',sum(dims))
 if i in (1,2,5,6):
  assert P==1 and Qs==[1,2,3] and ds==[2,2,2] and B==[6,8,8]
  for c in (1,2):
   D=(M[c][1]^(1<<P)).bit_length()-1 ^P
   expected=sorted([[p,0] for p in range(1,8)]+[[P,1],[Qs[c],2],[D,3]])
   assert ns[c]==[0,0,0] and sorted(v[15][c][0])==expected
   assert wedge(P,D)==s and wedge(Qs[c],D)==ts[c]
   u,z=v[15][c][2][0]
   assert u==D and z.bit_count()==1 and v[15][c][0][z.bit_length()-1]==[D,3]
   print('  point-carrier',c,D,eps(c,D))
 counts[(23+len(echelon(eps(c,u) for c in range(3) for u in [s,ts[c]])),sum(dims))]+=1
print('dimension table',sorted(counts.items()))
if len(sys.argv)>1:
 def generank3(Z):
  for xyz in combinations(Z,3):
   cc=[0]*4
   for bits in product(range(2),repeat=3):
    a,b,c=[xyz[i]>>(bits[i]*3)&7 for i in range(3)]
    cc[sum(bits)]^=(a&wedge(b,c)).bit_count()%2
   if any(cc):return True
  return False
 cnt=Counter()
 for l in open(sys.argv[1]):
  if not l.startswith('witness '):continue
  a=l.split();i=int(a[1]);Z=list(map(int,a[7:11]))
  assert int(a[2])==4 and a[11:15]==['maps','0','0','0'] and i in (1,2,5,6)
  assert generank3(Z)
  # Compute full 5-map wedge and pure span independently, directly on A^3+Z.
  def ten(p,x):return sum(x<<(15*i) for i in range(3) if p>>i&1)
  def vec(p,h):return sum(p<<(3*i) for i in range(5) if h>>i&1)
  def norm(p,x):return sum(wedge(p,x>>(3*i)&7)<<(3*i) for i in range(5))
  zs=[0]
  for z in Z:zs += [y^z for y in zs]
  pure=[ten(p,vec(p,h)) for p in range(1,8) for h in range(1,32) if vec(p,h>>3) in zs]
  full=range(9);full=[1<<i for i in full]+[z<<9 for z in Z]
  assert len(echelon(pure))==24
  assert len(echelon(norm(p,x) for p in range(1,8) for x in full))==15
  cnt[i]+=1
 assert cnt=={1:16,2:16,5:16,6:16}
 print('split witnesses',sorted(cnt.items()),'all pencil rank 3; pure 24, normal 15')
