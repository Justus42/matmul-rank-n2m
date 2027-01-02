from common import *
BX=[(p,c)for p in range(1,8)for c in range(3)]
BF={B:[i for i,(n,fr)in enumerate(FR)if fr[B[1]]==B[0]]for B in BX}
# L normal equations, fixed R residual representatives, modulo local P
M=[sum(1<<(3*BX.index((fr[k],k))+j)for k in (0,c)for j in range(3)if n>>j&1)for n,fr in FR for c in (1,2)]
L=[sum(((x>>i)&1)<<j for j,x in enumerate(M))for i in range(63)];assert rank(L)==39
R=[];sel=[];dirs=[]
for p,c in BX:
 own=(3,1,2)[c];other=(1,2,1)[c];toggle=(0x16,0x15,0x15)[c]
 R.append(sum((other^(own if toggle>>k&1 else 0))<<(2*e)for k,e in enumerate(BF[p,c])))
 i=BX.index((p,c));ss=[];ds=[]
 for j in range(3):
  x=L[3*i+j]
  if rank(ss+[x])>len(ss):ss.append(x);ds.append(j)
 assert len(ss)==2;sel+=ss;dirs.append(ds)
H=null(L,84);sy=lambda x:sum(((x&h).bit_count()%2)<<j for j,h in enumerate(H));T=[ten(c+1,8|p,4)for p,c in BX];assert canonical(fk([sy(r)for r in R]))==canonical(fk(T));print('normal L/range syndrome rank',rank(L),rank(T))
K=fk(sel+R);d=len(K);assert d==16
V={B:[sum(((w>>j)&1)<<i for i,w in enumerate(K))for j in (2*k,2*k+1,42+k)]for k,B in enumerate(BX)}
Z=[V[p,c][2]^V[p,2][2]for c in (0,1)for p in (1,2,4)]
Q=[null([V[p,c][2]for c,p in enumerate(fr)],d)for n,fr in FR]
Gamma=[]
for (n,fr),U in zip(FR,Q):
 for x in U:
  a,b,c=[sum(((V[p,k][j]&x).bit_count()%2)<<k2 for j,k2 in enumerate(dirs[BX.index((p,k))]))for k,p in enumerate(fr)]
  z=coord([fr[0],fr[2]],a^c);w=coord([fr[1],fr[2]],b^c);assert z is not None and w is not None;Gamma.append((z^w)>>1)
E=sum(Q,[]);assert rank(E)==rank(x|(v<<d)for x,v in zip(E,Gamma))==16
h=next(x&((1<<d)-1)for x in null([x|(v<<d)for x,v in zip(E,Gamma)],d+1)if x>>d&1)
assert all((h&x).bit_count()%2==v for x,v in zip(E,Gamma));assert all(not((h^xor(V[p,0][2]for p in range(1,8)))&x).bit_count()%2 for x in null(Z,d))
print('primary global gamma: state rank',rank(E),'gamma form',h,'z=0 equals sum common a_P')
# silent row-pair membership
Q2=[null(sum((V[p,c]for c,p in enumerate(fr)),[]),d)for n,fr in FR];assert all(len(U)==9 for U in Q2)
for i in range(3):
 E=[];Rhs=[]
 for (n,(p,q,r)),U in zip(FR,Q2):
  for f in U:E+=[ten(p,f,d),ten(q,f,d)];Rhs+=[(Z[i+3]&f).bit_count()%2,(Z[i]&f).bit_count()%2]
 assert rank(E)==rank(x|(v<<(3*d))for x,v in zip(E,Rhs))==45
 sol=next(x&((1<<(3*d))-1)for x in null([x|(v<<(3*d))for x,v in zip(E,Rhs)],3*d+1)if x>>(3*d)&1)
 count=0
 for (n,(p,q,r)),U in zip(FR,Q2):
  for coeff in range(1<<len(U)):
   x=xor(u for j,u in enumerate(U)if coeff>>j&1);z=sum((((sol>>(j*d))&x).bit_count()%2)<<j for j in range(3));assert (p&z).bit_count()%2==(Z[i+3]&x).bit_count()%2 and (q&z).bit_count()%2==(Z[i]&x).bit_count()%2;count+=1
 print('silent row',i,'rank',45,'states independently checked',count)
# explicit converse, all ℓ, h_B in M_B through same vanishing point form
B=[p|((1,2,3)[c]<<3)for p,c in BX];Cols=[ten(b,s,84) for b,s in zip([b for b in B for _ in range(2)],sel)];assert rank(Cols)==42
for ell in (1,2,4):
 target=xor(ten(B[i],R[i],84)for i,(P,c)in enumerate(BX)if (P&ell).bit_count()%2);co=coord(Cols,target);assert co is not None
 for x in range(32):
  a=[((P&ell).bit_count()%2)*((B[i]&x).bit_count()%2)for i,(P,c)in enumerate(BX)];hh=[((co>>i)&1)*((B[i//2]&x).bit_count()%2)for i in range(42)];assert xor(v for v,k in zip(sel,hh)if k)==xor(v for v,k in zip(R,a)if k)
 print('converse silent ℓ',ell,'32 scalar states checked')
