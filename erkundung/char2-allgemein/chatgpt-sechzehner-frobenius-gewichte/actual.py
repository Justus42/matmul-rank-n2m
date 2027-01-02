import verify as B
import weighted as K
from itertools import product
import random,json

def ten(p,x,m):return sum(x<<(m*j)for j in range(p.bit_length())if p>>j&1)
def coords(D,x):
 return next((h^(1<<len(D))for h in B.null(B.cols(D+[x],max((z.bit_length()for z in D+[x]),default=0)),len(D)+1)if h>>len(D)&1),None)
def Bker(C):return B.null(B.cols(C,max((x.bit_length()for x in C),default=0)),len(C))
def data(T,m,tag):
 B.brent(T,m);D=[[]for _ in range(3)];O=[];Z=[];Y=[0,0,0];Om=[]
 for i,(a,b,c) in enumerate(T):
  p=sum(((a>>(2*j)&1)<<j)for j in range(3));q=sum(((a>>(2*j+1)&1)<<j)for j in range(3));x=b>>m;y=b&((1<<m)-1);row=[(p,x),(q,y),(p^q,x^y)];Z.append(sum(ten(P,z,m)<<(3*m*d)for d,(P,z)in enumerate(row)))
  for d,(P,z)in enumerate(row):D[d].append(ten(P,z,m))
  if p and q and p!=q:O.append(row);Om.append(i)
  else:Y[next(d for d,(P,z)in enumerate(row)if not P)]+=1
 o=len(O);G={(P,c):B.basis(row[c][1]for row in O if row[c][0]==P)for P in range(1,8)for c in range(3)};D0=B.basis(sum(D,[]));D_O=[ten(P,x,m)for row in O for P,x in row];kc=5*m-len(T);dl=B.rank(D_O);Delta=sum(map(len,G.values()))-dl;S1=o-(3*m-len(D0));S2=sum(map(B.rank,D))-len(D0);theta=sum(map(B.rank,D))-B.rank(Z);S3=len(T)-6*m+o-theta
 if B.rank([ten(a,bb,2*m)for a,bb,cc in T])==len(T):assert S1+S2+S3==2*(len(T)-6*m+o)
 C=[ten(row[0][0],row[1][1],m)for row in O];Yc=Bker(D0+C);KK=[h>>len(D0)for h in Yc];assert len(KK)==S1
 gcols=[sum(x<<((3*(P-1)+c)*m)for c,(P,x)in enumerate(row))for row in O];L=Bker(gcols);b=len(L);c=B.rank(B.inter(L,KK,o))
 S=sum(B.rank([sum(((z>>j)&1)<<i for i,z in enumerate(L))for j,row in enumerate(O)if row[c][0]==P])for P in range(1,8)for c in range(3));Cp=[B.inter(B.inter(L,KK,o),B.null([1<<j for j,row in enumerate(O)if P in [p for p,x in row]],o),o)for P in range(1,8)]
 assert all(len(A)==len(B.inter(L,B.null([1<<j for j,row in enumerate(O)if P in [p for p,x in row]],o),o))for P,A in zip(range(1,8),Cp))
 assert S+Delta+4*c+sum(map(len,Cp))-B.rank(sum(Cp,[]))>=10*b
 assert S+Delta+7*c>=10*b
 # independent products -> class cap
 indep=B.rank([ten(a,bb,2*m)for a,bb,cc in T])==len(T)
 u=o-B.rank(T[i][2]for i in Om)
 if indep:assert c<=S1-u
 # affine relation dimension per color, homogeneous and constant ranks
 e=h=acol=0
 for d in range(3):
  DD=[ten(P,x,m)for P in range(1,8)for x in G[P,d]];e+=sum(len(G[P,d])for P in range(1,8))-B.rank(DD)
  # homogeneous linear map F -> tuple F(P) ∈ G (3*m unknowns)
  h+=len(B.null([ten(P,w,m)for P in range(1,8)for w in B.null(G[P,d],m)],3*m))
  acol+=len(B.null([w for P in range(1,8)for w in B.null(G[P,d],m)],m))
 # beta total constants of all group tensor-defects (including color overlap)
 Glist=[(P,x)for (P,d),U in G.items()for x in U];Gker=Bker([ten(P,x,m)for P,x in Glist]);beta=B.rank(B.xor(x for i,(P,x) in enumerate(Glist)if z>>i&1)for z in Gker)
 assert h>=3*acol and beta+h<=Delta
 # weighted actual relation spaces via finite v in F8; generic lower bound also holds at these nonzero evals
 R=[(row[0][1]|row[1][1]<<m)for row in O];Q=Bker(R);qB=len(Q)
 V=[(1,2,4),(1,4,6),(1,6,2)]
 WW=[]
 for v in V:
  cv=[K.XOR(a for i,a in enumerate(v)if P>>i&1)for P in range(1,8)]
  W=K.ker([K.pack(K.mul(K.inv(cv[P-1]),1) if ten(P,x,m)>>j&1 else 0 for c,(P,x) in enumerate(row)for j in range(3*m))for row in O]);WW.append(W)
  assert len(W)>=max(2*kc,b)
 # each W contains Λ; all W are inside Q
 Q8=[K.pack((z>>i)&1 for i in range(o))for z in Q];L8=[K.pack((z>>i)&1 for i in range(o))for z in L]
 assert K.rank(Q8+sum(WW,[]))==qB and all(K.rank(U+L8)==len(U)for U in WW)
 t=len(K.inter(WW[0],WW[1]))-b;assert all(len(K.inter(WW[i],WW[j]))-b==t for i,j in [(0,1),(0,2),(1,2)])
 assert len(K.inter(K.inter(WW[0],WW[1]),WW[2]))==b
 assert 3*t<=qB-b and 3*t<=2*h and 2*t<=h+acol
 assert qB+b+t>=4*kc and 3*(qB+b)+2*(Delta-beta)>=12*kc
 assert 2*(qB+b)+Delta-beta+acol>=8*kc
 assert qB+2*b+e+h>=6*kc
 print(tag,'m,r,θ,σ1,ξ,Δ,b,c,u,ρ,β,h,a_col,QB,weighted,t',m,len(T),theta,S1,S2,Delta,b,c,u,S-b,beta,h,acol,qB,[len(W) for W in WW],t,'indep',int(indep))
 return c,t

def rebuild(m,A):
 cols=[];pairs=[]
 for a,b in A:
  v=ten(a,b,2*m)
  if B.rank(cols+[v])>len(cols):cols.append(v);pairs.append((a,b))
 C=[0]*len(cols)
 for i,j in product(range(3),range(m)):
  v=ten(1<<(2*i),1<<j,2*m)^ten(1<<(2*i+1),1<<(m+j),2*m);h=coords(cols,v);assert h is not None
  for t in range(len(cols)):
   if h>>t&1:C[t]|=1<<(i*m+j)
 return [(a,b,c)for(a,b),c in zip(pairs,C)]

def main():
 for tag,m,T in B.load():data(T,m,str(tag))
 # known true 79er plus cancellation of identical products: exact but intentionally nonminimal
 _,m,T=B.load()[0];a,bb,c=T[0];data(T+[(a,bb,c),(a,bb,c)],m,'duplicate81')
 # build actual full Brent procedure with a one-normal group relation: six independent Ω products,
 # then complete with naive coordinate products and choose full product basis.
 fs=[fr for n,fr in __import__('mrd_certificate').FR if n==4]
 R=B.null([B.xor((1,2,3)[c]<<(2*i)for i,f in enumerate(fs)if f[c]==P)for P in range(1,4)for c in range(3)],12);X=B.cols(R,12);m=len(R)
 A=[(sum(((p>>j)&1)<<(2*j)|((q>>j)&1)<<(2*j+1)for j in range(3)),X[2*i+1]|(X[2*i]<<m))for i,(p,q,z) in enumerate(fs)]
 A += [(1<<(2*i+c),1<<(c*m+j))for i,j,c in product(range(3),range(m),range(2))]
 T=rebuild(m,A);c,t=data(T,m,'normal-circuit-completion');assert c>=1
 # independent-product nonstraff θ>0 and c>0, rather than a duplicate artefact.
 # Perturb the span by extra rank-one products and rechoose a basis; zero-C terms permitted.
 rng=random.Random(67);_,m,T=B.load()[0]
 for i in range(4):
  A=[(a,b)for a,b,c in T]+[(rng.randrange(1,64),rng.randrange(1,1<<(2*m)))for j in range(2+i)]
  data(rebuild(m,A),m,'augmented79-%d'%i)
if __name__=='__main__':main()
if __name__=='__main__':
 rng=random.Random(511)
 for m in (1,2,3):
  A=[(a,b)for a in range(1,64)if B.rank([sum(((a>>(2*j+c)&1)<<j)for j in range(3))for c in range(2)])==2 for b in range(1,1<<(2*m))];rng.shuffle(A)
  c,t=data(rebuild(m,A),m,'all-Omega-%d'%m)
 # Deliberately redundant complete Brent input, with all possible nonzero A of rank2 and B at m=1.
 m=1;A=[(a,b)for a in range(1,64)if B.rank([sum(((a>>(2*j+c)&1)<<j)for j in range(3))for c in range(2)])==2 for b in range(1,4)];T=rebuild(m,A);P={(a,b):c for a,b,c in T};data([(a,b,P.get((a,b),0))for a,b in A],m,'all-palette-redundant')
