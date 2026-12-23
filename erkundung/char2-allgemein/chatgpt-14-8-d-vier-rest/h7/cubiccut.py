from itertools import product,combinations
from collections import Counter,defaultdict

def rank(xs):
 b={}
 for x in xs:
  while x:
   i=x.bit_length()-1
   if i in b:x^=b[i]
   else:b[i]=x;break
 return len(b)

def cross(a,b):
 return sum((((a>>((i+1)%3)&1)*(b>>((i+2)%3)&1))^((a>>((i+2)%3)&1)*(b>>((i+1)%3)&1)))<<i for i in range(3))
def err(a,b,pts):
 a0,a1=a&7,a>>3;r=len(pts);b0,b1=b&((1<<r)-1),b>>r
 z=0
 for i,p in enumerate(pts):
  x,y=cross(a0,p),cross(a1,p);u,v=b0>>i&1,b1>>i&1
  z^=((x*u)|((x*v^y*u)<<3)|(y*v<<6))<<(9*i)
 return z

def prod(a,b,r): # rho order; target tau pairs swapped
 return sum(b<<(2*r*i) for i in range(6) if a>>i&1)

def vec(x):return tuple(map(int,x))

def reducer(xs):
 D={}
 def red(x):
  for i in sorted(D,reverse=True):
   if x>>i&1:x^=D[i]
  return x
 for x in xs:
  x=red(x)
  if x:D[x.bit_length()-1]=x
 return red,D

def dirs(c):return ((int(c==1),int(c==2),int(c==3)))
def ratios():
 S=set()
 for a,b,c,d in product(range(1,4),repeat=4):
  S.add(tuple(dirs(a)[i]+dirs(b)[i]-dirs(c)[i]-dirs(d)[i] for i in range(3)))
 return sorted(S)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))

def supported(a,b,r):
 return tuple(i for i in range(r) if ((a>>i)&1 or (a>>(i+3))&1)),tuple(i for i in range(r) if ((b>>i)&1 or (b>>(i+r))&1))
def req(a,b,r):
 L=[((a>>i)&1)|(((a>>(i+3))&1)<<1) for i in range(r)]; R=[((b>>i)&1)|(((b>>(i+r))&1)<<1) for i in range(r)]
 return {i:sub(dirs(L[i]),dirs(R[i])) for i in range(r) if R[i]}
def compat(req, F):
 if not req:return True
 i=next(iter(req)); return all(sub(F[j],F[i])==sub(t,req[i]) for j,t in req.items())

def cases(pts):
 r=len(pts);d3=r==3
 pure=[]
 for p in range(1,8):
  for k in range(1,4):
   a=(p if k&1 else 0)|(p<<3 if k&2 else 0);allowed=sum(1<<i for i,x in enumerate(pts) if x==p)
   for b in range(1,1<<(2*r)):
    if (b&((1<<r)-1))&~allowed or (b>>r)&~allowed:continue
    pure.append(prod(a,b,r))
 T=[prod(1<<i,1<<(r+j),r)^prod(1<<(i+3),1<<j,r) for i in range(3) for j in range(r)]
 # choose actual block (mod pure); same projected right b both triple constituents; shifts pure
 B={}
 for p in ([3,7] if d3 else [2] if pts[0]==pts[1] else [1,3,4]):
  for b in range(1,1<<(2*r)):
   if d3 and supported(p|(p<<3),b,r)[0]!=supported(p|(p<<3),b,r)[1]:continue
   for side in range(2):
    for k in ([1] if not side else [3]):
     aa=[(p if k&1 else 0)|(p<<3 if k&2 else 0)] if not side else [p,p<<3]
     E=[err(a,b,pts) for a in aa]
     if rank(E)!=len(aa):continue # nonpure on rankone cut must have nonzero coefficient; triple 2
     Y=[prod(a,b,r) for a in aa]
     red,D=reducer(pure+Y);er,_=reducer(E)
     Flist=[None]
     if d3:
      rq=req(p|(p<<3),b,r); i=next(iter(rq)); base={j:sub(t,rq[i]) for j,t in rq.items()};
      if len(base)==3:Flist=[tuple(base[i] for i in range(3))]
      else:
       j=next(j for j in range(3) if j not in base);poss={add(c,delta) for c in base.values() for delta in ratios()};
       Flist=[tuple({**base,j:c}[a] for a in range(3)) for c in sorted(poss)]
     for F in Flist:
      key=(side,p,tuple(sorted(D.values())),tuple(er(1<<i) for i in range(9*r)),F)
      B[key]=(red,er,T,F,b)
 O=[]
 for a in range(1,64):
  if not cross(a&7,a>>3):continue
  for b in range(1,1<<(2*r)):
   if d3:
    supp=supported(a,b,r)
    if supp[0]!=supp[1]:continue
   O.append((a,b,prod(a,b,r),err(a,b,pts),req(a,b,r) if d3 else None))
 for key,(red,er,T,F,bY) in B.items():
  # Rank-one Y restriction: fixed spatial vector d times linear L_i.
  p=key[1];rY=[];LL=[]
  for i,pt in enumerate(pts):
   l=(bY>>i&1)|((bY>>(i+r)&1)<<1);d=cross(p,pt)
   if d and l:rY.append(d)
   LL.append(l if d else 0)
  if len(set(rY))!=1:continue # only rank-one Y branch
  assert any(LL)
  # Any pair combination L_j W_i+L_i W_j is pure on Y; any W_i with L_i=0 is pure.
  # For generic z, evaluation of P1*K1 with Y zero lies in K0. Since K0<=1,
  # all these polynomial combinations have coefficients in the *same* binary K0.
  pairs=[(i,j) for i in range(r) for j in range(i+1,r) if LL[i] or LL[j]]
  zeros=[i for i in range(r) if not LL[i]]
  def poly_mul(l,arr):
   a=[0]*4
   for i,x in enumerate(arr):
    if l&1:a[i]^=x
    if l&2:a[i+1]^=x
   return a
  M=defaultdict(list)
  for a,b,x,w,rr in O:
   if d3 and not compat(rr,F):continue
   n=cross(a&7,a>>3);wi=[[w>>(9*i+3*j)&7 for j in range(3)] for i in range(r)]
   pp=[wi[i] for i in zeros]+[[x^y for x,y in zip(poly_mul(LL[j],wi[i]),poly_mul(LL[i],wi[j]))] for i,j in pairs]
   if any(v not in (0,n) for arr in pp for v in arr):continue
   sig=tuple(sum((v==n)<<i for i,v in enumerate(arr)) for arr in pp)
   M[sig].append((er(w),red(x),n))
  Tp=sorted(set(red(t) for t in T)-{0})
  zz=tuple(0 for _ in range(len(zeros)+len(pairs)))
  for sig in sorted(M):
   if sig==zz:continue # rank2 W evaluated; Y rank1 -> at least one pure nonzero combo
   if any(not a for a in sig[:len(zeros)]):continue # each rank-one zero-Y W is nonzero
   if not d3 and any(not a for a in sig):continue # D2 eval injective, every included pair combo nonzero
   G=defaultdict(set)
   # nonzero channel must have at least three non-coloop normal points
   nns=set(t for _,_,t in M[sig]);
   if len(nns)<3:continue
   while True:
    nn=set(a for a in nns if rank(nns-{a})==rank(nns))
    if nn==nns:break
    nns=nn
   if len(nns)<3:continue
   for k,x,t in M[sig]:
    if t in nns:G[k].add(x)
   for k,x,_ in M.get(zz,[]):G[k].add(x)
   G={k:sorted(v) for k,v in G.items()}
   yield (*key,tuple(LL),sig),G,Tp

if __name__=='__main__':
 for pts in ((7,7),(3,5),(3,7),(1,2,4)):
  C=Counter();N=0
  for k,G,T in cases(pts):
   # fast dimension-only necessary: full projected target span and rank <= 3 keyspace
   N+=1;R=rank(x for L in G.values() for x in L);C[(k[0],len(G),R,rank(T))]+=1
  print(pts,N,'groups hist',C)
