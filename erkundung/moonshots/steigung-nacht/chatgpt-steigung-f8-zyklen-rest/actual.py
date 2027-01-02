from check import *
from pathlib import Path
from framebase import en as e8, val as v8, sc as s8, base as b8, rank as r8, ker as k8, MU,IV,lin as l8,rho,v as v0
# Binary maximal common transporters on Omega, plus path constraints on Y.
def Ttest(T,m):
 assert brent(T,m);r=len(T)
 P=[sum((a>>(2*j)&1)<<j for j in range(3))for a,b,c in T]
 Q=[sum((a>>(2*j+1)&1)<<j for j in range(3))for a,b,c in T]
 O=[i for i,(p,q)in enumerate(zip(P,Q))if cross(p,q)]
 R0=[b>>m for a,b,c in T]; R1=[b&((1<<m)-1)for a,b,c in T]
 pp=[P,Q,[p^q for p,q in zip(P,Q)]];rr=[R0,R1,[p^q for p,q in zip(R0,R1)]]
 ub=Bker([T[i][1]for i in O]);u=len(ub)
 def w(u0):
  return [Blin([rr[c][i] if pp[c][i]==j else 0 for i in O],u0)for c in range(3)for j in range(1,8)]
 W=[sum(x<<(m*j)for j,x in enumerate(w(u0)))for u0 in ub];t=rank(W);lam=u-t
 # Verify F8 moment model for every v in 24 planes, choosing reps in embedded F8.
 fs=[];fit=[]
 vals=[1]
 for _ in range(6):vals.append(MU[vals[-1]][rho])
 for b in vals[1:]:
  for c in vals[1:]:
   if c in (b,1^b):continue
   v=[1,b,c]
   a=[0]+[v[0]*(p&1)^v[1]*((p>>1)&1)^v[2]*((p>>2)&1)for p in range(1,8)]
   assert len(set(a))==8
   # maps on U_B: scaled moments in V^3⊗X.
   K=[]
   for u0 in ub:
    w0=w(u0);z=0
    for cc in range(3):
     for i in range(3):
      zz=0
      for p in range(1,8):
       if p>>i&1:zz^=s8(e8((w0[cc*7+p-1]>>j)&1 for j in range(m)),IV[a[p]])
      z^=zz<<(6*m*(3*cc+i))
    K.append(z)
   dim=len(k8(K));fs.append(dim)
 print('Brent m,r,Omega,U_B,Lambda,T,24 moment kernel bounds',m,r,len(O),u,lam,t,min(fs),max(fs))
 assert len(fs)==24
 if r+len(O)==6*m:assert min(fs)>=2*(5*m-r)
T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open(Path(__file__).with_name('s0.json')))]
Ttest(T,16)
TT,m=moving();Ttest(TT,m)
a,b,c=T[0];assert not brent([(a,b,c^1)]+T[1:],16)
print('negative: corrupted Brent rejected')
