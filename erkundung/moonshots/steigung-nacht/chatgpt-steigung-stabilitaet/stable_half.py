from kerproj import *
from pilot import *
def target(m,outer=3):return [ten(1<<(2*i),1<<j,2*m)^ten(1<<(2*i+1),1<<(m+j),2*m)for i in range(outer)for j in range(m)]
def quotient(a,b,m):
 h=[0]*3
 x=b&((1<<m)-1);y=b>>m
 for i in range(3):
  p=(a>>(2*i))&1;q=(a>>(2*i+1))&1
  h[i]=((x if p else 0)^(y if q else 0))|((y if p else 0)<<m)|((x if q else 0)<<(2*m))
 return sum(h[i]<<(3*m*i)for i in range(3))
def contract(d,h,m):
 return XOR((d>>(i*m))&((1<<m)-1)for i in range(9)if h>>i&1)
# polynomial det over GF2 (small dimension 6, 8 rows)
def mulp(a,b):
 return XOR(a<<i for i in range(b.bit_length())if b>>i&1)
def gcdp(a,b):
 while b:
  while a and a.bit_length()>=b.bit_length():a^=b<<(a.bit_length()-b.bit_length())
  a,b=b,a
 return a
def detp(M):
 n=len(M);d={0:1}
 for row in M:
  e={}
  for mask,x in d.items():
   for j,v in enumerate(row):
    if v and not mask>>j&1:
     m=mask|(1<<j);e[m]=e.get(m,0)^mulp(x,v)
  d=e
 return d.get((1<<n)-1,0)
def pencil(D,m):
 maps=[(h,[contract(d,h,m)for d in D])for h in range(1,64)]
 maps=[(h,c)for h,c in maps if rank(c)==len(D)]
 for h,F in maps:
  for k,G in maps:
   if h>=k:continue
   M=[[(F[j]>>i&1)|((G[j]>>i&1)<<1)for j in range(len(D))]for i in range(m)]
   g=0;directs=[]
   for I in itertools.combinations(range(m),len(D)):
    v=detp([M[i]for i in I]);g=gcdp(g,v);directs.append((I,v))
    if g==1:return h,k,directs
 return None

def make():
 R=(7,42,45);U=(9,38,47);m,T,P=construction(R,U)
 D=[quotient(a,b,m)for a,b,c in T];assert rank(D)==6
 print('local pencil',pencil(D,m))
 # D_R: 9-vector sliding chain, rank-one A on outer row3 left-inner 1
 Y=[]
 for j in range(m+1):
  x=(1<<j) if j<m else 0;y=(1<<(j-1)) if j>0 else 0
  Y.append((1<<4,x|(y<<m),0))
 S=basis(target(m)+[ten(a,b,2*m)for a,b,c in T+Y]);assert len(S)==39
 D0=basis([quotient(a,b,m)for a,b,c in T+Y]);assert len(D0)==15
 N=null(S,12*m);P=[]
 for a in range(1,64):
  equations=[XOR((s>>(i*2*m))&((1<<(2*m))-1)for i in range(6)if a>>i&1)for s in N]
  P.extend((a,b)for b in null(equations,2*m))
 SP=basis(ten(a,b,2*m)for a,b in P)
 def intdim(L,R):return rank(L)+rank(R)-rank(L+R)
 print('saturated product dim',len(SP),'target intersection',intdim(SP,target(m)))
 for i in range(3):print('row',i,'intersection',intdim(SP,target(m)[i*m:(i+1)*m]))
 print('saturated labels',Counter(a for a,b in P))
 return T,Y,S,P
if __name__=='__main__':make()
