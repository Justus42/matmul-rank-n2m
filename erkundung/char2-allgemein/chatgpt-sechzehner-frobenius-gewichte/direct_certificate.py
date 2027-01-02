"""Direct MRD class filter; no six-normal or NK input required."""
from cf import class_operator,restrict
from mrd_certificate import *
# First, coefficient representatives of the actual primary normal system.
M=[sum(1<<(3*BX.index((fr[k],k))+j)for k in (0,c)for j in range(3)if n>>j&1)for n,fr in FR for c in (1,2)]
L=cols(M,63);R=[];sel=[];dirs=[]
for p,c in BX:
 own=(3,1,2)[c];other=(1,2,1)[c];toggle=(0x16,0x15,0x15)[c]
 R.append(sum((other^(own if toggle>>k&1 else 0))<<(2*e)for k,e in enumerate(BF[p,c])))
 i=BX.index((p,c));ss=[];ds=[]
 for j in range(3):
  x=L[3*i+j]
  if rank(ss+[x])>len(ss):ss.append(x);ds.append(j)
 sel+=ss;dirs.append(ds)
K=deps(sel+R);d=len(K);assert d==16
V={B:[sum(((w>>j)&1)<<i for i,w in enumerate(K))for j in (2*k,2*k+1,42+k)]for k,B in enumerate(BX)}
Z=[V[p,c][2]^V[p,2][2]for c in (0,1)for p in (1,2,4)]
H=[17,34,28];rows=[xor(Z[j]for j in range(6)if a>>j&1)for a in null(H,6)]
Q=[null(rows+[V[p,c][2]for c,p in enumerate(fr)],d)for n,fr in FR]
Q0=basis(sum(Q,[]));assert len(Q0)==13 and set(map(len,Q))=={10}
gamma=[]
for (n,fr),U in zip(FR,Q):
 for x in U:
  a,b,c=[sum(((V[p,k][j]&x).bit_count()%2)<<k2 for j,k2 in enumerate(dirs[BX.index((p,k))]))for k,p in enumerate(fr)]
  z=coord([fr[0],fr[2]],a^c);w=coord([fr[1],fr[2]],b^c);assert z is not None and w is not None
  gamma.append((z^w)>>1)
gamma=sum(b<<i for i,b in enumerate(gamma));G=cols(sum(Q,[]),d);inds=[];gg=[]
for j,x in enumerate(G):
 if rank(gg+[x])>len(gg):gg.append(x);inds.append(j)
coordg=coord(gg,gamma);assert coordg is not None
gm=xor(1<<j for i,j in enumerate(inds)if coordg>>i&1)
assert all(((gm&x).bit_count()%2)==((gamma>>j)&1)for j,x in enumerate(sum(Q,[])))
test=xor(V[p,0][2]for p in range(1,8));assert all(not((gm^test)&x).bit_count()%2 for x in inter(Q0,null(Z,d),d))
print('primary: scalar dimension 13; 42 spaces dim 10; CF global; on z=0 equals sum common a_P')
# Secondary silent space: enforce the two additional h coordinates at each box.
E=[null(sum((V[p,c]for c,p in enumerate(fr)),[])+rows,d)for n,fr in FR]
Q,d,obs=compress(E,d,[V[B][2]for B in BX]);assert d==12 and set(map(len,Q))=={6}
C=class_operator(Q,d);G=cols(sum(Q,[]),d);assert len(C)==3 and rank(C+G)==rank(G)
Qf=restrict(Q,d,C);Qf0=basis(sum(Qf,[]));assert len(Qf0)==9 and set(map(len,Qf))=={3}
assert all(not((obs[BX.index((p,c))]^obs[BX.index((p,2))])&x).bit_count()%2 for p in range(1,8)for c in (0,1)for x in Qf0)
# z=0 remains, NOT silence! Exactly where class-kernel common-missing point subspaces enter.
assert rank([sum(((a&x).bit_count()%2)<<j for j,x in enumerate(Qf0))for a in obs])==6
print('secondary: scalar dimension 12; 42 spaces dim 6; 3 global CF forms; residual 9, all z=0, a-rank6')
# Independent six-point line-extension check for the common a_P argument.
for P in range(1,8):
 pts=[Q for Q in range(1,8)if Q!=P];lines=[n for n in range(1,8)if (n&P).bit_count()%2];eq=[sum(1<<i for i,Q in enumerate(pts)if not(n&Q).bit_count()%2)for n in lines]
 vals=[sum(((Q>>j)&1)<<i for i,Q in enumerate(pts))for j in range(3)]
 assert rank(eq)==3 and rank(null(eq,6)+vals)==3
 assert not xor(ten(Q,Q,3)for Q in range(1,8))
print('missing-point: all seven four-line charts extend linearly; sum of seven squares zero')
