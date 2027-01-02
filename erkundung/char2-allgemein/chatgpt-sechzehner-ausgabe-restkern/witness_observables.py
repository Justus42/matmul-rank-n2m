import json
from actual_frames import *
J=json.load(open('actual_pair_witness.json'));T=J['terms'];m=J['m'];W,F,sq,sig3=rank8pairs(T,m);w=K.inter(F[0],F[1])[0];O=[(a,b,c)for a,b,c in T if B.rank(p_q(a))==2];ww=K.unpack(w,len(O));Bmom=[]
for c in range(3):
 for exp in (5,4):
  vals=[]
  for i,(a,b,_)in enumerate(O):
   p,q=p_q(a);x=b>>m;y=b&((1<<m)-1);s=vdot(V[0],(p,q,p^q)[c]);ss=1
   for j in range(exp):ss=K.mul(ss,s)
   z=(x,y,x^y)[c];vals.append(K.sc(K.pack((z>>j)&1 for j in range(m)),K.mul(ss,ww[i])))
  Bmom.append(K.XOR(vals))
M=[K.XOR(K.sc(K.pack(((b>>m if d==0 else b)&((1<<m)-1))>>j&1 for j in range(m)),K.mul(ww[i],vdot(V[0],p_q(a)[0])))for i,(a,b,c)in enumerate(O))for d in []]
print('pair Bmom rank',K.rank(Bmom),'with all square',K.rank(Bmom+sum(sq,[])))
