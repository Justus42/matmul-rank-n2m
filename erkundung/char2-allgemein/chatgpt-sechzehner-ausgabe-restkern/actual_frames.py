import verify as B,weighted as K
from actual import ten,Bker
from actual_universal import p_q,vdot,V
from itertools import product
import json

def rank8pairs(T,m,vs=V):
 Q0=[];O=[];Z=[];D=[[],[],[]];Y=[[],[],[]]
 for i,(a,b,c) in enumerate(T):
  p,q=p_q(a);x=b>>m;y=b&((1<<m)-1);row=[(p,x),(q,y),(p^q,x^y)];Z.append(sum(ten(P,z,m)<<(3*m*d)for d,(P,z)in enumerate(row)))
  for d,(P,z)in enumerate(row):D[d].append(ten(P,z,m))
  if p and q and p!=q:O.append(row);Q0.append(i)
  else:Y[next(d for d,(P,z)in enumerate(row)if not P)].append(i)
 v=B.rank(Z);sig3=sum(v-B.rank(D[c])-len(Y[c])for c in range(3));o=len(O)
 # kernel of second actual frame directly on f coefficients over all terms
 W=[];F=[];M=[];coef=[];sq=[]
 for vv in vs:
  aa=[vdot(vv,p_q(a)[0])for a,b,c in T];bb=[vdot(vv,p_q(a)[1])for a,b,c in T]
  d=[K.mul(K.mul(a,b),a^b)for a,b in zip(aa,bb)]
  Q=[[K.mul(a,a)for a in aa],[K.mul(a,b)for a,b in zip(aa,bb)],[K.mul(b,b)for b in bb]]
  # for each q list target iff three paths zero and v contraction of N=sum p⊗y zero.
  cols=[]
  for t,(a,b,c) in enumerate(T):
   p,q=p_q(a);x=b>>m;y=b&((1<<m)-1);vrow=K.pack([K.mul(vdot(vv,p), (y>>i)&1)for i in range(m)])
   ZZ=K.pack((Z[t]>>i)&1 for i in range(9*m))|(vrow<<(27*m))
   cols.append(sum(K.sc(ZZ,Q[j][t])<<(j*30*m)for j in range(3)))
  F0=K.ker(cols);w=[K.pack(K.mul(K.unpack(f,len(T))[t],d[t])for t in Q0)for f in F0];assert K.rank(w)==len(F0)
  # W from weighted group kernel
  cv=[vdot(vv,P)for P in range(1,8)];W0=K.ker([K.pack(K.inv(cv[P-1]) if ten(P,x,m)>>j&1 else 0 for c,(P,x) in enumerate(row)for j in range(3*m))for row in O])
  # choose actual output normal line w_v via dual v,v² and v⁴
  vv2=tuple(K.mul(x,x)for x in vv);vv4=tuple(K.mul(x,x)for x in vv2)
  cross=(K.mul(vv[1],vv2[2])^K.mul(vv[2],vv2[1]),K.mul(vv[2],vv2[0])^K.mul(vv[0],vv2[2]),K.mul(vv[0],vv2[1])^K.mul(vv[1],vv2[0]))
  Dv=K.XOR(K.mul(a,b)for a,b in zip(cross,vv4));assert Dv
  # extract square output right vectors via v^4 contraction.
  R=[]
  for j in (0,2):
   for f in F0:
    ff=K.unpack(f,len(T));R.append(K.pack(K.XOR(K.mul(K.mul(ff[t],Q[j][t]),K.mul(vdot(vv4,p_q(a)[0]),(b>>z)&1))for t,(a,b,c) in enumerate(T))for z in range(m)))
  assert K.rank(R)==2*len(F0)
  assert K.rank(w+W0)==len(W0) and len(W0)-len(w)<=sig3
  # exact Y-extendability obstruction: the Ω-only w/c list in the color-nullspace
  yy=[]
  for c in range(3):
   YY=K.bas(K.pack((Z[t]>>j)&1 for j in range(9*m))for t in Y[c]);yy.append({(x.bit_length()-1)//3:x for x in YY})
  def rr(x,R):
   for j in sorted(R,reverse=True):
    z=(x>>(3*j))&7
    if z:x^=K.sc(R[j],z)
   return x
  ob=[]
  for h in W0:
   h0=K.unpack(h,o);res=[]
   for c in range(3):
    z=K.XOR(K.sc(K.pack((Z[t]>>j)&1 for j in range(9*m)),K.mul(h0[i],K.inv(cv[O[i][c][0]-1]))) for i,t in enumerate(Q0))
    res.append(rr(z,yy[c]))
   ob.append(sum(x<<(27*m*c)for c,x in enumerate(res)))
  assert K.rank(ob)==len(W0)-len(w)
  assert K.rank([K.combine(W0,h)for h in K.ker(ob)]+w)==len(w)
  if sig3==0:assert len(W0)==len(w)
  W.append(W0);F.append(w);sq.append(R)
 return W,F,sq,sig3
if __name__=='__main__':
 for tag,m,T in B.load():
  vs=[(1,a,b)for a in range(2,8)for b in range(1,8)if b not in (0,1,a,a^1)]
  W,F,sq,sig3=rank8pairs(T,m,vs);print(tag,'sigma3',sig3,'dim W,F',set(map(len,W)),set(map(len,F)),'pair right intersection ranks',sorted(set(len(K.inter(A,B))for i,A in enumerate(sq)for B in sq[i+1:])), 'all rank',K.rank(sum(sq,[])))
 J=json.load(open('actual_pair_witness.json'));W,F,sq,sig3=rank8pairs(J['terms'],J['m']);print('actual pair model sigma3',sig3,'W,F',list(map(len,W)),list(map(len,F)),'pair intersection',len(K.inter(F[0],F[1])),'square ranks',list(map(len,sq)),K.rank(sum(sq,[])))
