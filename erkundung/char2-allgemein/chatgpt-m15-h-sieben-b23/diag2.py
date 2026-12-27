import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diag import *
from itertools import combinations
def unvec(x,deg):return tuple((x>>((deg+1)*i))&((1<<(deg+1))-1) for i in range(3))
def vec(v,deg):return sum(x<<((deg+1)*i) for i,x in enumerate(v))
def syz(c,deg):
 out=[]
 for x in range(1<<(3*(deg+1))):
  v=unvec(x,deg)
  if mul(v[0],c[0])^mul(v[1],c[1])^mul(v[2],c[2])==0:out.append(x)
 return out
def dets(a,b):return [mul(a[i],b[j])^mul(a[j],b[i]) for i,j in [(0,1),(0,2),(1,2)]]
def divided(a,b):
 assert b
 q=0
 while a and a.bit_length()>=b.bit_length():
  k=a.bit_length()-b.bit_length();q^=1<<k;a^=b<<k
 return q if not a else None
def wcoeff(a,b):
 A=[col(a,i) for i in range(3)]
 return [[mul(col(b,i), A[k]) if j!=i and j!=k and i!=k else 0 for i in range(3)] for j in range(3) for k in []] if False else [[mul(col(b,i),A[3-i-j]) if i!=j else 0 for i in range(3)] for j in range(3)]
def permit(c,P,d0,d1):
 # d0,d1 degree bound on the unknown T, not P; 0 means k supported Omega.
 A,B=P
 i,j=next((x,y) for x,y in [(0,1),(0,2),(1,2)] if mul(A[x],B[y])^mul(A[y],B[x]))
 de=mul(A[i],B[j])^mul(A[j],B[i])
 hits=set()
 for a in range(1,64):
  for b in range(1,64):
   if not allowed(a,b,c):continue
   T0=[];T1=[]
   for W in wcoeff(a,b):
    x=divided(mul(W[i],B[j])^mul(W[j],B[i]),de)
    y=divided(mul(W[i],A[j])^mul(W[j],A[i]),de)
    if x is None or y is None or x.bit_length()>d0+1 or y.bit_length()>d1+1:break
    if any(mul(x,A[k])^mul(y,B[k])!=W[k] for k in range(3)):break
    T0.append(x);T1.append(y)
   else:
    # independent checks of l dot T =0. For Y, degree-0 k is zero; linear T divisible kappa
    l=[col(a,k) for k in range(3)]
    assert not (mul(l[0],T0[0])^mul(l[1],T0[1])^mul(l[2],T0[2]))
    assert not (mul(l[0],T1[0])^mul(l[1],T1[1])^mul(l[2],T1[2]))
    if not rank2(a):
     kap=next(x for x in l if x)
     if d0==0:
      if any(T0):continue
     elif any(x not in (0,kap) for x in T0):continue
     if any(x not in (0,kap) for x in T1):continue
    hits.add((a,b))
 return hits
def models(c):
 L=syz(c,1);out=set()
 for a,b in combinations(L[1:],2):
  a,b=canonical((a,b));A,B=unvec(a,1),unvec(b,1)
  if any(dets(A,B)):out.add((A,B))
 return sorted(out)
def models_quad(c):
 L=syz(c,1);Q=syz(c,2);out=set()
 for a in L[1:]:
  B=unvec(a,1)
  mod=basis([vec(B,2),vec(tuple(x<<1 for x in B),2)])
  for q in Q[1:]:
   q=red(q,mod);A=unvec(q,2)
   if any(dets(A,B)):out.add((A,B))
 return sorted(out)
def reps():
 rows=[tuple(tuple(t) for t in json.loads(x)['exponents']) for x in (Path(__file__).resolve().parent/'data'/'diag3-rest.jsonl').read_text().splitlines()]
 from itertools import permutations
 perms=list(permutations(range(3)))
 def canon(C):return min(tuple(tuple(C[i][j] for j in b) for i in a) for a,b in product(perms,repeat=2))
 return sorted(Counter(canon(C) for C in rows).items())
if __name__=='__main__':
 for C,sz in reps():
  c=tuple(poly(x) for x in C)
  stat={}
  for mode,ms in [('linear',models(c)),('quadratic',models_quad(c))]:
   # Group identical permitted products, proven safe because quotient filter sees only them.
   H={}
   for P in ms:
    X=frozenset(permit(c,P,1 if mode=='linear' else 0,1))
    H.setdefault(X,[]).append(P)
   print('P models',C,mode,'rows',len(ms),'product sets',len(H), 'sizes',sorted(Counter(map(len,H)).items()),flush=True)
   for u in ((1,2,3) if mode=='linear' else (3,)):
    cnt=0;blocks=spaces=0;maxgoal=0;positives=[]
    for perm,P in H.items():
     # inexpensive preliminary full universal test
     S=basis(prod(a,b) for a,b in perm)
     if any(red(x,S) for x in T):continue
     pos,st=test(C,u,4-u,permit=perm,quiet=True)
     blocks+=st[0];spaces+=st[1];maxgoal=max(maxgoal,st[2])
     if pos:
      cnt+=len(P);positives.extend(P)
    print('K1',C,mode,'u',u,'kept',cnt,'blocks',blocks,'spaces',spaces,'goal',maxgoal,'rows',positives,flush=True)
