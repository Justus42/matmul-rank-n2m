import verify as B,weighted as K
from Htarget import Hdata
from Hmoment import transport
from actual_frames import rank8pairs
from actual import ten,Bker
import json
from itertools import product

def img(C,x):return B.xor(C[i]for i in range(len(C))if x>>i&1)
def resdata(T,m,tag):
 B.brent(T,m);K0,F,D,O=transport(T,m);n=len(K0);Z=B.null(B.cols(F,3*n),m);z=len(Z);o=len(O)
 H,HS,G,L,OO,Om,Y=Hdata(T,m);b=len(L)
 assert O==OO or all(tuple(x)==tuple(y)for x,y in zip(O,OO))
 D0=B.basis(ten(p,x,m)for p,x in D);kap=2*m-len(D0);D_R=B.inter(D0,[ten(p,x,m)for p in (1,2,4)for x in Z],3*m);d=len(D_R);assert d==2*z-kap
 Dt=[B.basis(ten(P,x,m)for P,x in D[c::3])for c in range(3)];xi=sum(map(len,Dt))-len(D0)
 Gz={box:B.inter(U,Z,m)for box,U in G.items()};Dr=[B.basis(ten(P,x,m)for (P,c),U in Gz.items()if c==j for x in U)for j in range(3)];dr=sum(map(len,Dr));assert dr<=d+xi
 Ac=[B.null([w for P in range(1,8)for w in B.null(G[P,c],m)],m)for c in range(3)];ac=sum(map(len,Ac));A=B.null([w for P in range(1,8)for w in B.null(B.basis(x for c in range(3)for x in G[P,c]),m)],m);a=len(A);assert all(B.rank(Z+U)==len(Z)for U in Ac+[A]);assert 3*a<=d and 3*ac<=d+xi
 # rank of residual point-local and skew syzygy spaces, coefficient support bound
 ZP=[B.null([B.xor(((P>>j)&1)*((row>>(j*m))&((1<<m)-1))for j in range(3))for row in B.null(D_R,3*m)],m)for P in range(1,8)]
 Dloc=B.basis(ten(P,x,m)for P,U in enumerate(ZP,1)for x in U);dl=len(Dloc)
 DU=B.rank((x>>(j*m))&((1<<m)-1)for x in D_R for j in range(3));assert DU<=dl+3*(d-dl)-2*a
 R=[]
 for i in range(3):
  for w in B.null(D_R,3*m):
   row=0
   for j,(p,q)in enumerate([(0,1),(0,2),(1,2)]):
    if i==p:row^=((w>>(q*m))&((1<<m)-1))<<(j*m)
    if i==q:row^=((w>>(p*m))&((1<<m)-1))<<(j*m)
   R.append(row)
 ed=len(B.null(R,3*m));assert 3*a<=ed<=d;assert 3*a<=dl
 # Q_B and full common transporter evaluation per group
 Qt=Bker([row[0][1]|(row[1][1]<<m)for row in O]);q=len(Qt)
 hs=[];Ncols=[];Lcols=[];gcols=[]
 for row in O:
  p,x=row[0];q0,y=row[1];Gp=img(F,x);Gq=img(F,y);h=sum(((Gp>>(3*j+(p&-p).bit_length()-1))&1)<<j for j in range(n));assert Gp==sum(p<<(3*j)for j in range(n)if h>>j&1);assert Gq==sum(q0<<(3*j)for j in range(n)if h>>j&1)
  hs.append(h);Ncols.append(ten(B.cross(p,q0),h,n));Lcols.append(sum(h<<((3*(P-1)+c)*n)for c,(P,x)in enumerate(row)));gcols.append(sum(x<<((3*(P-1)+c)*m)for c,(P,x)in enumerate(row)))
 assert B.rank(Ncols)==3*n
 Q_L=[img(Lcols,w)for w in Qt];Q_N=[img(Ncols,w)for w in Qt];r0=q-B.rank(Q_N);g0=q-B.rank(Q_L)-b
 assert g0>=0 and r0>=b+g0 and r0<=o-3*n
 # residual ambient group tuples with each color sum zero
 amb=sum(sum(len(Gz[P,c])for P in range(1,8))-B.rank(sum((Gz[P,c]for P in range(1,8)),[]))for c in range(3))
 assert g0<=amb and 3*amb<=5*dr+3*ac
 # exact common pure path lower bound 3ac-(amb-g0), no minimality assumption
 J=B.basis(sum(Ac,[]));Zpath=[sum(ten(P,x,m)<<(3*m*c)for c,(P,x)in enumerate(row))for row in O]
 # actual pfad all terms
 VP=[]
 for aa,bb,cc in T:
  p,q0=p_q_local(aa);x=bb>>m;y=bb&((1<<m)-1);row=[(p,x),(q0,y),(p^q0,x^y)];VP.append(sum(ten(P,x,m)<<(3*m*c)for c,(P,x)in enumerate(row)))
 dpure=len(B.inter(B.basis(VP),[ten(P,x,m)<<(3*m*c)for P in (1,2,4)for x in J for c in range(3)],9*m));assert dpure>=3*ac-(amb-g0)
 W,Fv,sq,sig3=rank8pairs(T,m);t=len(K.inter(W[0],W[1]))-b
 assert b+3*t<=r0 and 3*t<=g0
 k=5*m-len(T);assert o+q+b>=3*n+6*k and q+2*b+g0>=6*k
 # weighted kernels map to v lines in normal and ell, kernel residual tested via exact ranks
 L8=[K.pack((x>>i)&1 for i in range(21*n))for x in Lcols];G8=[K.pack((x>>i)&1 for i in range(3*n))for x in Ncols]
 for vv,W0 in zip(V0,W):
  cv=[vdot_local(vv,P)for P in range(1,8)]
  for w in W0:
   ell=K.unpack(K.combine(L8,w),21*n);vals=[]
   for c in range(3):
    Lc=[K.mul(ell[c*n+j],K.inv(cv[0]))for j in range(n)];vals.append(Lc)
    assert all(ell[((3*(P-1)+c)*n+j)]==K.mul(cv[P-1],Lc[j])for P in range(1,8)for j in range(n))
   Nv=K.unpack(K.combine(G8,w),3*n);assert Nv==[K.mul(vv[i],K.XOR(vals[c][j]for c in range(3)))for i in range(3)for j in range(n)]
 print(tag,'N,z,d,dl,ed,A,ac,g0,amb,r0,QB,b,t,dpure',n,z,d,dl,ed,a,ac,g0,amb,r0,q,b,t,dpure)

def p_q_local(a):return sum(((a>>(2*i))&1)<<i for i in range(3)),sum(((a>>(2*i+1))&1)<<i for i in range(3))
def vdot_local(v,P):return K.XOR(x for i,x in enumerate(v)if P>>i&1)
V0=[(1,2,4),(1,4,6),(1,6,2)]
if __name__=='__main__':
 for t,m,T in B.load():resdata(T,m,str(t))
 J=json.load(open('actual_pair_witness.json'));resdata(J['terms'],J['m'],'actual_pair')
