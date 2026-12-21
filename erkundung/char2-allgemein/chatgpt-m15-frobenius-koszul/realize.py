from windows import *
from pathlib import Path
import functools,sys
def null(B,m):
 B=sorted(basis(B))
 piv=sum(1<<(x.bit_length()-1) for x in B)
 ans=[]
 for i in range(m):
  if piv>>i&1:continue
  z=1<<i
  for x in B:
   if (z&x).bit_count()%2:z^=1<<(x.bit_length()-1)
  ans.append(z)
 return ans
def exterior(k,p):
 return [[sum(1<<j for j in c) for c in itertools.combinations(range(k),r)] for r in (p,p+1)]
def blockcols(Q,k,p):
 A,B=exterior(k,p);J={z:j for j,z in enumerate(B)}
 X=[]
 for a in A:
  for i in range(30):
   x=0
   for j in range(k):
    if not a>>j&1:x^=Q[j][i]<<(45*J[a|(1<<j)])
   X.append(x)
 return X,len(A),len(B)
def trans(X,m):
 H=[0]*m
 for j,x in enumerate(X):
  for i in bits(x):H[i]|=1<<j
 return H
def constraints(P,pat,m):
 R=[]
 for x in P:
  for S in pat:
   y=0
   for j in bits(S):y^=(x>>(m*j))&((1<<m)-1)
   R.append(y)
 return R
def transport(Q,k,p,rank):
 X,a,b=blockcols(Q,k,p)
 P=null(X,45*b);R=null(trans(X,45*b),30*a)
 A,B=exterior(k,p)
 vecs={}
 for u in range(1,1<<k):
  wpat=[sum(1<<j for j,b in enumerate(B) if b&a==a and (b^a)&u) for a in A]
  vpat=[sum(1<<i for i,a in enumerate(A) if b&a==a and (b^a)&u) for b in B]
  vecs[u]=(basis(constraints(R,vpat,30)),basis(constraints(P,wpat,45)))
 return vecs
def directions(F):
 C=basis(F); coords={0:0}
 for j,v in enumerate(C):coords.update({u^v:x^(1<<j) for u,x in list(coords.items())})
 return coords
def tensor(T,coords):
 v=0
 for u,a,b in T:
  M=sum(b<<(45*i) for i in bits(a))
  for j in bits(coords[u]):v^=M<<(1350*j)
 return v
def permitted(F,S,Y,cache):
 E=[([],[]) for _ in F]
 cursor=0;used=0
 C=directions(F)
 for k in range(1,6):
  for Z in DD[k]:
   I,b,c,V,W,Q,K=S[cursor]
   n=sum(Y[i] for i in bits(I)); assert n>=c
   if n==len(V):
    N=null(V,30)
    for i in bits(I):E[i][0].extend(N)
   if n==len(W):
    N=null(W,45)
    for i in bits(I):E[i][1].extend(N)
   for p,(rank,coeff) in enumerate(K,1):
    if n*coeff!=rank:continue
    used+=1
    key=(cursor,p)
    if key not in cache:cache[key]=transport(Q,k,p,rank)
    D=cache[key];Zb=basis(Z)
    for i in bits(I):
     qu=sum(((z&C[F[i]]).bit_count()%2)<<j for j,z in enumerate(Zb));assert qu
     a,b=D[qu];E[i][0].extend(a);E[i][1].extend(b)
   cursor+=1
 return [(null(V,30),null(W,45)) if y else ([],[]) for (V,W),y in zip(E,Y)],used
def linear(F,G,Y,S,cache):
 E,used=permitted(F,S,Y,cache)
 caps=[min(y,*map(len,e)) for y,e in zip(Y,E)]
 if any(sum(caps[i] for i in bits(I))<c for I,b,c,*_ in S):return 'dim',used,[list(map(len,e)) for e in E]
 key=('span',tuple((tuple(sorted(v)),tuple(sorted(w))) for v,w in E))
 if key in cache:
  stat,dat=cache[key];return stat,used,dat
 C=directions(F);B={};terms=[]
 for u,(V,W) in zip(F,E):
  for v in V:
   for w in W:
    x=tensor([(u,v,w)],C);h=1<<len(terms);terms.append((u,v,w))
    while x:
     j=x.bit_length()-1
     if j not in B:B[j]=(x,h);break
     y,z=B[j];x^=y;h^=z
 x=tensor(G,C);h=0
 while x:
  j=x.bit_length()-1
  if j not in B:
   dat=[len(terms),len(B)];cache[key]=('span',dat);return 'span',used,dat
  y,z=B[j];x^=y;h^=z
 TT=comp([terms[i] for i in bits(h)],0)
 assert tensor(TT,C)==tensor(G,C)
 stat='hit' if len(TT)<=sum(Y) else 'linear-only'
 dat=[len(terms),len(B),len(TT),TT if stat=='hit' else []];cache[key]=(stat,dat)
 return stat,used,dat
if __name__=="__main__":
 for name,p,l,d,F,s,G,Y in windows():
  if any(not x.startswith('--') for x in sys.argv[1:]) and name not in sys.argv[1:]:continue
  fn=Path(name+'.txt.sol')
  if not fn.exists():continue
  ys=[list(map(int,l.split())) for l in fn.read_text().splitlines()]
  if '--subset' in sys.argv: ys=ys[:100]
  if not ys:continue
  S=system(F,G);out=[];cache={}
  for y in ys:
   out.append(linear(F,G,y,S,cache))
   if out[-1][0]=='hit':
    P=comp(induced(read(p),l,d),0);A=[t for t in P if t[0] not in F]+out[-1][2][-1]
    verify(A,15);assert len(A)<=74
    json.dump(A,open('74er.json','w'));print('HIT',name,flush=True);exit()
  print(name,len(ys),dict(collections.Counter(z[0] for z in out)),flush=True)
  json.dump(out,open(name+('.subset.real' if '--subset' in sys.argv else '.real'),'w'))
