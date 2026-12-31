from saturation import *
from math import comb
from functools import lru_cache
@lru_cache(None)
def ext(k,s,a):
 D=list(combinations(range(k),s));E=list(combinations(range(k),s+1));ids={x:i for i,x in enumerate(E)}
 return tuple(sum(1<<ids[tuple(sorted(t+(j,)))]for j in range(k)if (a>>j&1) and j not in t)for t in D)
def ten(x,y,w):
 return sum(y<<(i*w)for i in range(x.bit_length())if x>>i&1)
def trans(X,h):
 return [sum(1<<j for j,x in enumerate(X)if x>>i&1)for i in range(h)]
def gauge(F,U):
 P=piv(U);V=basis([red(x,P)for x in F]);return len(V),{a:solve_sum(V,red(a,P))for a in F}
def wedge(T,F,U,s,z):
 k,D=gauge(F,U);w=32 if z==1 else 48;other=48 if z==1 else 32
 n=sum(t[0] not in U for t in T);cap=comb(k-1,s)
 if cap*n>min(w*comb(k,s+1),other*comb(k,s)):return None
 E={a:ext(k,s,D[a])for a in F}
 # column image of each summand: b⊗im G
 im=[ten(x,t[z],w)for t in T if t[0] not in U for x in basis(E[t[0]])];assert len(im)==n*cap
 if rk(im)<n*cap:return None
 R={a:trans(E[a],comb(k,s+1))for a in F}
 im2=[ten(x,t[3-z],other)for t in T if t[0] not in U for x in basis(R[t[0]])]
 if rk(im2)<n*cap:return None
 # both pure spans independent => literal map rank sum.
 return (U,s,z,cap,k,E,R,basis(im),basis(im2))
def wedge_rows(T,F,withwedge=True):
 A=sorted(F-{0});n=len(T);orig=[sum(t[0]==a for t in T)for a in A]
 cons=[];S={frozenset({0})};dim=len(F).bit_length()-1
 for d in range(dim):
  for U in sorted(S,key=lambda x:tuple(sorted(x))):
   c=tuple(int(a not in U) for a in A);r=sum(x*y for x,y in zip(c,orig))
   good=[]
   for s in range((dim-d)//2+1 if withwedge else 1):
    for z in (1,2):
     v=wedge(T,F,U,s,z)
     if v is not None:good.append(v)
   if good:cons.append((U,c,r,good))
  S={frozenset(set(W)|{x^v for x in W})for W in S for v in A if v not in W}
 return cons
def wcalc(T,F,rows=None,w=None,detail=False):
 A=sorted(F-{0});rows=wedge_rows(T,F)if rows is None else rows
 w=balanced(rows,A,len(T))if w is None else w
 if not w:return None
 B={a:{z:[1<<i for i in range(32 if z==1 else 48)]for z in [1,2]}for a in A}
 for (U,c,r,tests),wi in zip(rows,w):
  if not wi:continue
  for _,s,z,cap,k,E,R,V1,V2 in tests:
   D1,D2=piv(V1),piv(V2)
   for a in A:
    if a in U:continue
    for ax,RR,D in ((z,E[a],D1),(3-z,R[a],D2)):
     W=32 if ax==1 else 48;RR=basis(RR)
     for x in RR:
      R0=B[a][ax];B[a][ax]=[combvec(R0,k)for k in ker([red(ten(x,y,W),D)for y in R0])]
 d=sum(w[j]*rows[j][2]for j in range(len(rows)))//len(T)
 assert all(sum(w[j]*rows[j][1][i]for j in range(len(rows)))<=d for i in range(len(A)))
 assert d>0
 for i,a in enumerate(A):
  if sum(w[j]*rows[j][1][i]for j in range(len(rows)))<d:B[a]={1:[],2:[]}
 old={a:{z:basis([t[z]for t in T if t[0]==a])for z in (1,2)}for a in A}
 assert all(not red(x,piv(B[a][z]))for a in A for z in [1,2]for x in old[a][z])
 excess=sum(len(B[a][1])*len(B[a][2]) for a in A)-sum(len(old[a][1])*len(old[a][2]) for a in A)
 V=[ten(a,ten(x,y,48),32*48)for a in A for x in B[a][1]for y in B[a][2]]
 if detail:return B,rows,w,V
 return len(rows),sum(x>0 for x in w),excess,(len(V),rk(V)),[(tuple(sorted(U)),wi,[(v[1],v[2])for v in tests])for (U,c,r,tests),wi in zip(rows,w) if wi],d
if __name__=='__main__':
 T=load('s0')
 for F in [{a for a in range(64)if not a&16},{a for a in range(64)if not a&32},set(range(64))]:
  T0=[t for t in T if t[0] in F];print('window',len(F),len(T0),flush=True);r=wcalc(T0,F);print(r[:4]if r else None,flush=True)
