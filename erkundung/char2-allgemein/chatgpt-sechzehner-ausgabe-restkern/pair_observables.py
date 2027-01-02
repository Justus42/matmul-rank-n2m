import weighted as K
from mrd_certificate import FR
from actual_universal import AOL,AY,p_q,vdot,V,coeff
# universal scalar endpoint variables over GF8, for all Ω and independent Y contributions to f and g
labels=[(a,1,0,0)for a in AOL]+[(a,0,1,0)for a in AY]+[(a,0,0,1)for a in AY]
o=len(AOL);r=len(labels);Q=[coeff(*t)for t in labels];P=[p_q(a)for a,w,f,g in labels]
rows=[]
for j in range(6):
 for c in range(3):
  for outer in range(3):
   z=[0,0]*r
   for t,(p,q)in enumerate(P):
    pc=(p,q,p^q)[c]
    if pc>>outer&1:
     if c!=1:z[2*t]=Q[t][j]
     if c!=0:z[2*t+1]=Q[t][j]
   rows.append(K.pack(z))
 for v in [V[j//3]]+([V[j//3+1]] if j%3!=1 else []):
  z=[0,0]*r
  for t,(p,q)in enumerate(P):z[2*t+1]=K.mul(vdot(v,p),Q[t][j])
  rows.append(K.pack(z))
R=K.bas(rows);print('eq rank',len(R),'vars',2*r)
def power(a,r):
 z=1
 for _ in range(r):z=K.mul(z,a)
 return z
def obs(c,r):
 z=[0,0]*len(labels)
 for i,(p,q)in enumerate(P[:o]):
  t=(p,q,p^q)[c];w=power(vdot(V[0],t),r)
  if c!=1:z[2*i]=w
  if c!=0:z[2*i+1]=w
 return K.pack(z)
D=[K.mul(K.mul(vdot(V[0],p),vdot(V[0],q)),vdot(V[0],p^q))for p,q in P[:o]]
M=[K.pack(y for i,(p,q)in enumerate(P)for j in (0,1)for y in [power(D[i],e)if i<o and j==c else 0])for e in (1,2,4)for c in (0,1)]
B=[obs(c,j)for c in range(3)for j in (5,4)]
# rank of all group moments observed modulo full target equations
r0=len(R)
print('group defect coeff rank',K.rank(R+B)-r0,'square output moment rank',K.rank(R+M[:4])-r0,'intersection rank',K.rank(R+B)-r0+K.rank(R+M[:4])-r0-(K.rank(R+B+M[:4])-r0))
print('all normal weight moment rank',K.rank(R+M)-r0,'with group',K.rank(R+B+M)-r0)
# determine any universal relation among beta,gamma and two square output pairs
RR=K.ker(R+B+M[:4]);print('relations only B/M', [K.unpack(x, r0+len(B)+4)[r0:]for x in RR])
# all target slot outer coefficients (rank constraints), compare to beta/gamma.
N=[K.pack(z if j%2==1 else 0 for i,(p,q)in enumerate(P)for j in (0,1)for z in [Q[i][k] if p>>d&1 else 0])for k in range(6)for d in range(3)]
print('target row rank',K.rank(R+N)-r0,'with B',K.rank(R+B+N)-r0)
# quotient right variables by R (packed coefficients) with fixed reduction
piv={(x.bit_length()-1)//3:x for x in R}
def red(x):
 for i in sorted(piv,reverse=True):
  a=(x>>(3*i))&7
  if a:x^=K.sc(piv[i],a)
 return x
I=[i for i in range(2*r)if i not in piv];deflate=lambda x:K.pack(K.unpack(x,2*r)[i]for i in I)
X=[deflate(red(1<<(3*i)))for i in range(2*r)];m=len(I)
def tx(P,x):return sum(x<<(3*m*j)for j in range(3)if P>>j&1)
DD=[]
for j in range(3):
 Dcol=[]
 for i,(p,q)in enumerate(P):
  pp=(p,q,p^q)[j];xx=(X[2*i],X[2*i+1],X[2*i]^X[2*i+1])[j]
  if pp:Dcol.append(tx(pp,xx))
 DD.append(K.bas(Dcol))
def stat(obs,name):
 J=K.bas(deflate(red(x))for x in obs);A=[tx(p,x)for p in (1,2,4)for x in J];D=[K.inter(d,A)for d in DD]
 print(name,'width',len(J),'D colors',list(map(len,D)),'D0',K.rank(sum(D,[])),'total density',sum(map(len,D))/len(J)if J else 0)
 return J,D
print('universal right',m,'full path ranks',list(map(len,DD)))
stat(B,'beta gamma');stat(M[:4],'two square outputs');stat(M,'all normal moments');stat(B+M[:4],'beta gamma & square');stat(B+M,'beta gamma & all normal');stat(N,'all target rows');stat(B+N,'beta gamma & target rows');stat(B+N+M,'everything')
D0=K.bas(sum(DD,[]));Cl=[tx(p,X[2*i+1])for i,(p,q)in enumerate(P[:o])];print('universal pair D0',len(D0),'class rank',K.rank(D0+Cl)-len(D0),'o',o,'complement',3*m-len(D0))
