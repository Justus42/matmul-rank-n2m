from itertools import product, permutations, combinations
import sys
def mul(x,y):
 z=0
 while y:
  if y&1:z^=x
  y>>=1;x<<=1
 return z
def rem(x,y):
 while x and x.bit_length()>=y.bit_length():x^=y<<(x.bit_length()-y.bit_length())
 return x
def gcd(x,y):
 while y:x,y=y,rem(x,y)
 return x
def div(x,y):
 q=0
 while x and x.bit_length()>=y.bit_length():
  k=x.bit_length()-y.bit_length();q^=1<<k;x^=y<<k
 assert not x
 return q
def basis(rows):
 D={}
 for r in rows:
  r=list(r)
  for j,g in D.items():
   if r[j]:
    a,b=r[j],g[j]
    r=[mul(b,x)^mul(a,y) for x,y in zip(r,g)]
    d=0
    for x in r:d=gcd(d,x)
    if d>1:r=[div(x,d) for x in r]
  if any(r):D[next(i for i,x in enumerate(r) if x)]=r
 return D
def independent(r,D):
 r=list(r)
 for j,g in D.items():
  if r[j]:
   a,b=r[j],g[j];r=[mul(b,x)^mul(a,y) for x,y in zip(r,g)]
 return any(r)
def col(a,b,d,U,x,y):
 f=[(x>>i&1)|((y>>i&1)<<1) for i in range(3)]
 A=[(a>>i&1)|((b>>i&1)<<1) for i in range(3)]
 q=[(ai if U>>j&1 else 0)^(f[j] if d>>i&1 else 0) for i,ai in enumerate(A) for j in range(3)]
 h=[(f[i] if U>>j&1 else 0)^(f[j] if U>>i&1 else 0) for i,j in combinations(range(3),2)]
 return q+h
def mx(n):return {0:0,1:2,160:1,161:3}[n]
def check(m,n,N,states):
 x,y=mx(m),mx(n)
 assert (x,y) in ((0,3),(3,0),(3,3))
 x,y=(4,3) if not x else (3,y^4)
 C=[[col(a,b,d,U^e,x,y) for e in (0,4)] for a,b,d,U in states]
 pts=[a for a in range(1,8) if (a&N).bit_count()%2==0]
 I=[col(a,b,0,4,x,y) for a,b in permutations(pts,2)]
 ans={}
 examples={}
 for masks in product((1,2,3),repeat=4):
  cs=[v for A,k in zip(C,masks) for i,v in enumerate(A) if k>>i&1]
  L=len(cs)
  if L>7:continue
  group=[[int(i==j) for j,k in enumerate(masks) for a in range(k.bit_count())] for i in range(4)]
  for r in range(8-L):
   for ids in combinations(range(6),r):
    cols=cs+[I[i] for i in ids]
    D=basis(zip(*cols))
    if all(independent([int(i==j) for j in range(L+r)],D) for i in range(L+r)) and all(independent(g+[0]*r,D) for g in group):
     total=L+r
     ans[total]=ans.get(total,0)+1
     examples.setdefault(total,(masks,ids))
 return ans,examples
if __name__ == "__main__":
    records={}
    for l in open(sys.argv[1]):
     if not l.startswith("FOUR "):continue
     _,kind,m,n,A,u,B,v,c,N,*tail=l.split()
     key=(int(m),int(n),int(N),tuple(tuple(map(int,x.split(",")[:4])) for x in tail))
     records.setdefault(key,set()).add(int(kind))
    template=((1,2,2,1),(2,1,1,2),(1,3,2,1),(2,3,1,2))
    expect=set()
    for B,N in ((2,4),(4,2),(6,6)):
        C=next(k for k in (2,4,6) if k!=B)
        outer=lambda d:(1 if d&1 else 0)^(B if d&2 else 0)^(C if d&4 else 0)
        for m,n in ((0,161),(161,0),(161,161)):
            side=lambda a,b: (a,b) if not m else ((b,a) if not n else (a^b,b))
            key=tuple(sorted((*side(outer(a),outer(b)),outer(d),eta) for a,b,d,eta in template))
            expect.add((m,n,N,key))
    actual={(m,n,N,tuple(sorted(v))) for m,n,N,v in records}
    assert actual==expect
    print("canonical shapes",len(actual),"symmetry orbit verified")
    print("patterns",len(records))
    counts={}
    for key,types in sorted(records.items()):
     a,e=check(*key)
     for t in types:
      j=(t,tuple(sorted(a.items())))
      counts[j]=counts.get(j,0)+1
     print(*key,a,e)
    print("hist",sorted(counts.items()))
    assert len(records)==9 and counts=={(0,((6,60),(7,392))):9,(1,((6,60),(7,392))):9}
    
