from pathlib import Path
from itertools import combinations
from functools import reduce
from operator import xor
from collections import Counter

def span(xs):
 d={}
 for x in xs:
  x=red(x,d)
  if x:d[x.bit_length()-1]=x
 return d
def red(x,d):
 for k in sorted(d,reverse=True):
  if x>>k&1:x^=d[k]
 return x
def ker(rows,n):
 d=span(rows);out=[]
 for j in range(n):
  if j in d:continue
  x=1<<j
  for k in sorted(d):
   if (x&d[k]).bit_count()%2:x|=1<<k
  out.append(x)
 return out
def cross(a,b):
 return sum((((a>>j&1)*(b>>k&1))^((b>>j&1)*(a>>k&1)))<<i for i,j,k in [(0,1,2),(1,2,0),(2,0,1)])
def vec(x,j):
 return sum(((x>>(6*i+j))&1)<<i for i in range(3))
def polmul(x,y):
 z=0
 while y:
  if y&1:z^=x
  y>>=1;x<<=1
 return z
def mod(x,y):
 while x.bit_length()>=y.bit_length():x^=y<<(x.bit_length()-y.bit_length())
 return x
def mul(x,y,d):return mod(polmul(x,y),{2:7,3:11,8:283}[d])
def inv(x,d):return next(y for y in range(1,1<<d) if mul(x,y,d)==1)
def rr8(T):
 d=8;A=[[((t>>(6*i+5))&1)^(((t>>(6*i+4))&1)*2) for t in T] for i in range(3)]
 piv=[]
 for j in range(len(T)):
  k=next((k for k in range(len(piv),3) if A[k][j]),None)
  if k is None:continue
  i=len(piv);A[i],A[k]=A[k],A[i];v=inv(A[i][j],d);A[i]=[mul(v,x,d) for x in A[i]]
  for k in range(3):
   if k!=i:
    c=A[k][j];A[k]=[x^mul(c,y,d) for x,y in zip(A[k],A[i])]
  piv.append(j)
 assert len(piv)==len(T)-1
 v=[0]*len(T);v[next(j for j in range(len(T)) if j not in piv)]=1
 for i,j in enumerate(piv):v[j]=reduce(xor,(mul(A[i][k],v[k],d) for k in range(len(T))),0)
 return [reduce(xor,(v[j] for j,t in enumerate(T) if t>>i&1),0) for i in range(18)]


def rr(T,d):
 # actual specialisation relation; first coefficient tuple in register convention
 for a in range(1,1<<(d*len(T))):
  b=[reduce(xor,((a>>(d*j)&((1<<d)-1)) for j,t in enumerate(T) if t>>i&1),0) for i in range(18)]
  if all(mul(b[6*i+4],2,d)==b[6*i+5] for i in range(3)):return b
 raise ValueError(T)

def xi(a,b,R,d):
 if not cross(a&7,a>>3):return 0
 left=[((a>>i)&1)^(((a>>(3+i))&1)*2) for i in range(3)]
 k=next(i for i in range(3) if left[i])
 et=[mul(inv(left[k],d),((b>>(6*k+j))&1)^(((b>>(18+6*k+j))&1)*2),d) for j in range(6)]
 g=[reduce(xor,(mul(R[6*i+j],et[j],d) for j in range(6)),0) for i in range(3)]
 assert reduce(xor,(g[i] for i in range(3) if a>>i&1),0)==mul(2,reduce(xor,(g[i] for i in range(3) if a>>(3+i)&1),0),d)
 return reduce(xor,(g[i] for i in range(3) if a>>(3+i)&1),0)
def w(a,b):
 p=(a&7) or (a>>3)
 return cross(p,vec(b>>18,4))
def prod(a,b):
 b=(b>>18)|((b&((1<<18)-1))<<18)
 return reduce(xor,(b<<(36*i) for i in range(6) if a>>i&1),0)
def eps(a,b):
 # direct coordinate expansion, not derived from prod()
 p,q=a&7,a>>3
 b0=b&((1<<18)-1);b1=b>>18
 def t(p,b):return reduce(xor,(b<<(18*i) for i in range(3) if p>>i&1),0)
 return t(p,b0)|((t(p,b1)^t(q,b0))<<54)|(t(q,b1)<<108)
def target(p,y):
 return (y<<(36*p))^(y<<(36*(p+3)+18))
def evaluate(a,b,g,z,d):
 # evaluate over GF(16), primitive polynomial x^4+x+1. Local identity
 # coefficients of polynomial degree <=3 are equivalent to four distinct samples.
 def m(x,y):return mod(polmul(x,y),19)
 A=[((a>>i)&1)^m((a>>(3+i))&1,z) for i in range(3)]
 V=[((b>>(6*i+g))&1)^m((b>>(18+6*i+g))&1,z) for i in range(3)]
 return A,V,m
def eqs(a,b):
 out=0;shift=0
 for z in [0,1,2,3]:
  for g in range(5):
   A,V,m=evaluate(a,b,g,z,4)
   if g==4:
    _,W,_=evaluate(a,b,5,z,4)
    V=[v^m(z,w) for v,w in zip(V,W)]
   for i,j in [(0,1),(0,2),(1,2)]:
    out|=(m(A[i],V[j])^m(A[j],V[i]))<<shift;shift+=4
 return out
def local(a,T):
 cols=[eqs(a,1<<j) for j in range(36)]
 rows=[sum(((c>>i)&1)<<j for j,c in enumerate(cols)) for i in range(240)]
 return ker(rows+list(T)+[t<<18 for t in T],36)
def linlift(bs,feature,restrict=None):
 # basis of kernel and list of ALL signatures with representative
 d={};zero=[]
 for b in bs:
  s=feature(b)
  while s:
   k=s.bit_length()-1
   if k in d:
    v,r=d[k];b^=r;s^=v
   else:d[k]=(s,b);break
  if not s:zero.append(b)
 ff=[(0,0)]
 for s,b in d.values():ff += [(x^s,y^b) for x,y in ff]
 return zero,ff


def cutspaces(T,L,line):
    v=line.split(); wpos=v.index('wp')+1;wps=list(map(int,v[wpos:wpos+7]));spec=sum(1<<p for p in range(1,8) if wps[p-1]>1)
    pc,F,pol=map(int,v[-3:]);out=[]
    for p in range(1,8):
        rows=[reduce(xor,((t>>(6*j))&63 for j in range(3) if p>>j&1),0) for t in T]
        labs=ker(rows+([F] if p==pc else []),6)
        permitted=[j for j in range(8) if wps[p-1]>>j&1]
        ys,_=linlift(L[p],lambda b:min(w(p,b)^j for j in permitted))
        if p==pc:
            # Reconstruct the register convention: leading-bit elimination and then increasing pivot order.
            f={}
            for b in ys:
                h=w(p,b)
                while h:
                    k=h.bit_length()-1
                    if k not in f:f[k]=b;break
                    b^=f[k];h=w(p,b)
            reps=[(0,0)]
            for k,b in sorted(f.items()):reps += [(x^w(p,b),y^b) for x,y in reps]
            assert len(reps)==len(permitted)
            lookup={h:(j,x) for j,(h,x) in enumerate(reps)}
            def val(b):
                j,x=lookup[w(p,b)];x^=b;i=(p&-p).bit_length()-1
                s=((F&(x>>(6*i))).bit_count()%2)|(((F&(x>>(18+6*i))).bit_count()%2)<<1)
                for k in range(len(f)):
                    if j>>k&1:s^=(pol>>(2*k))&3
                return s
            ys,_=linlift(ys,val)
        out.append((labs,ys))
    return spec,out
