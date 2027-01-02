from common import *
def mixed(T,m,tag):
 brent(T,m);assert rank(sum(bb<<(2*m*j)for j in range(6)if a>>j&1)for a,bb,cc in T)==len(T)
 O,Pi,Y,I,D,L,*_=data(T,m);o=len(O);b=len(L)
 D0=basis(sum(D,[]));Ccols=[red(ten(row[0][0],row[1][1],m),D0)for row in O];cl=b-rank(xor(Ccols[j]for j in range(o)if l>>j&1)for l in L);assert cl==0
 # K′, weights in actual Ω list coordinates and basis Λ coordinates
 W=[(l,i)for i in range(3)for l in L];ww=[[sum(1<<j for j,row in enumerate(O)if row[c][0]>>i&1)&l for l,i in W]for c in range(3)]
 K=fk([red(x,L0)|(red(y,L0)<<o) for x,y in zip(ww[0],ww[1]) for L0 in (basis(L),)])
 V=[[coord(L,xor(x for j,x in enumerate(ww[c])if z>>j&1))for z in K]for c in range(3)];assert all(x is not None for U in V for x in U)
 J=basis(x|(y<<b)for x,y in zip(V[0],V[1]));assert len(J)==len(K)
 # good axes, construct corresponding Λ-basis and Z operators on A=direct sum axes
 A=[];ZA=[];axes=[];Ls=[]
 for i in range(3):
  U=fk(V[i]);L0=[]
  for h in U:
   x=xor(v for j,v in enumerate(V[(i+1)%3])if h>>j&1);z=xor(v for j,v in enumerate(K)if h>>j&1);assert x
   A.append(x);ZA.append(z);axes.append(i);L0.append(x)
  Ls.append(L0)
 a=len(A);assert rank(A)==a
 D0=basis(A)
 for i in range(b):
  if red(1<<i,D0):D0=basis(D0+[1<<i]);A.append(1<<i);ZA.append(0);axes.append(3)
 assert len(A)==b
 Zj=[[0]*b for j in range(3)];Wc=[[0]*b for c in range(3)]
 for q in range(b):
  co=coord(A,1<<q);assert co is not None
  for j in range(3):Zj[j][q]=xor((z>>(j*b))&((1<<b)-1)for i,z in enumerate(ZA)if co>>i&1)
  for c in range(3):Wc[c][q]=xor(x for i,x in enumerate(A)if co>>i&1 and axes[i]!=3 and axes[i]!=c)
 def app(M,x):return xor(u for j,u in enumerate(M)if x>>j&1)
 F={(P,c):[xor(Zj[j][i]for j in range(3)if P>>j&1)^Wc[c][i]for i in range(b)]for P in range(1,8)for c in range(3)}
 U={(P,c):basis(sum(((l>>t)&1)<<i for i,l in enumerate(L))for t,row in enumerate(O)if row[c][0]==P)for P in range(1,8)for c in range(3)}
 M={key:null(W,b)for key,W in U.items()};S=sum(map(len,U.values()))
 for key,Op in F.items():assert all(red(x,M[key])==0 for x in Op)
 Csyn=fk([sum(x<<(b*j)for j in range(4)if (P|8)>>j&1)^(sum(x<<(b*j)for j in range(4)if (P|8)>>j&1)<<4*b)if c==2 else (sum(x<<(b*j)for j in range(4)if (P|8)>>j&1)<<(4*b*c))for (P,c),Y0 in M.items()for x in Y0]);delta_syn=len(Csyn)-3*len(J);assert delta_syn>=0
 Oq=[]
 for axis,L0 in enumerate(Ls):
  eq=[]
  for x in L0:
   AA={key:app(Op,app(Op,x))^app(Op,x)for key,Op in F.items()}
   # syndrome affine differences: z0(P) and z1(P) linear
   z0=[AA[1<<j,0]^AA[1<<j,2]for j in range(3)];z1=[AA[1<<j,1]^AA[1<<j,2]for j in range(3)]
   assert all(AA[P,c]^AA[P,2]==xor(Z[j]for j in range(3)if P>>j&1)for P in range(1,8)for c,Z in enumerate((z0,z1)))
   eq.append(sum(red(z1[j]|(z0[j]<<b),J)<<(2*b*j)for j in range(3)))
  G=[xor(x for j,x in enumerate(L0)if h>>j&1)for h in fk(eq)];assert len(L0)-len(G)<=delta_syn
  for x in G:
   assert all(red(app(Z,x),basis(L0))==0 for Z in Zj)
   assert all(app(Z,app(Z,x))==app(Z,x)for Z in Zj)
   assert all(app(Z,app(Q,x))==app(Q,app(Z,x))for Z,Q in combinations(Zj,2))
  # reconstruct eigenvectors on controlled subspace: cut sorted distinct products
  # use block projections B_j via coordinates in extended axis basis A
  def Bop(Z,x):
   co=coord(A,app(Z,x));return xor(v for i,v in enumerate(A)if co>>i&1 and axes[i]==axis)
  def prod(Zs,x):
   for Z in reversed(Zs):x=Bop(Z,x)
   return x
  H=fk([sum(red(prod([Zj[i]for i in range(3)if w>>i&1],x),basis(G))<<(b*w)for w in range(8))for x in L0])
  X=[xor(x for i,x in enumerate(L0)if y>>i&1)for y in H];assert len(X)>=len(L0)-8*(len(L0)-len(G))
  eig=[[]for _ in range(8)]
  for x in X:
   for v in range(8):
    z=x
    for j in reversed(range(3)):z=Bop(Zj[j],z)^(z if not v>>j&1 else 0)
    if not z:continue
    assert all(app(Zj[j],z)==(z if v>>j&1 else 0)for j in range(3));assert v!=0;eig[v].append(z)
  assert rank(sum(eig,[]))>=len(X)
  Oq.append((axis,len(L0),len(G),[rank(U0)for U0 in eig]))
 print(tag,'b,j,a,δsyn',b,len(J),a,delta_syn,'axis sectors (dim,good,eigen by direction)',Oq)
 assert sum(sum(x[3])for x in Oq)>=a-24*delta_syn
 return a,delta_syn,Oq

def direct_sum(parts):
 m=sum(z for z,T in parts);T=[];off=0
 for n,U in parts:
  for a,b,c in U:
   bb=((b&((1<<n)-1))<<off)|((b>>n)<<(m+off));cc=sum(((c>>(n*j))&((1<<n)-1))<<(m*j+off)for j in range(3));T.append((a,bb,cc))
  off+=n
 brent(T,m);return m,T

def rotate(T,m):
 Z=[]
 for a,b,c in T:
  p=sum(((a>>(2*j))&1)<<j for j in range(3));q=sum(((a>>(2*j+1))&1)<<j for j in range(3));x=b>>m;y=b&((1<<m)-1);Z.append((aform(q,1)^aform(p^q,2),(y^x)|(y<<m),c))
 brent(Z,m);return Z
if __name__=='__main__':
 for tag in ('s0.json','3x2x17-r84-gf2.json','3x2x18-r89-gf2.json','k4-actual.json','left2-positive.json','eta-scalar13.json'):
  m,T=load(tag);mixed(T,m,tag)
 m,T=load('s0.json');T1=rotate(T,m);T2=rotate(T1,m);n,U=direct_sum([(m,T),(m,T1),(m,T2)]);a,d,X=mixed(U,n,'mixed 3×79');assert a==6 and d==0 and [x[1] for x in X]==[2,2,2]
 n0,T0=load('left2-positive.json');n,U=direct_sum([(m,T),(m,T1),(n0,T0)]);a,d,X=mixed(U,n,'mixed 2×79 plus left2');assert a==4 and d==0
