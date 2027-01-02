from check import *
from pathlib import Path
import json,itertools
from model import basis as bs,rank as brank,null
def red(x,B):
 for b in sorted(B,reverse=True):
  if x>>(b.bit_length()-1)&1:x^=b
 return x
def test(T,m,tag):
 assert brent(T,m);D=[];Om=[]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1)
  D.extend([ten(p,x,m),ten(q,y,m),ten(p^q,x^y,m)])
  if cross(p,q):Om.append((p,q,x,y))
 D=bs(D);o=len(Om);r=len(T);kap=2*m-len(D)
 # Sym degree2/3 monomials as exponent counts; check quotient
 def products(d):
  mon=list(itertools.combinations_with_replacement(range(3),d));pre=list(itertools.combinations_with_replacement(range(3),d-1))
  ix={z:i for i,z in enumerate(mon)}
  return bs(sum(((b>>(i*m))&((1<<m)-1))<<(ix[tuple(sorted(z+(i,)))]*m)for i in range(3))for b in D for z in pre),mon
 B2,P2=products(2);h2=6*m-len(B2)
 for i in range(3):
  j=P2.index((i,i))
  assert all(not red(1<<(j*m+k),B2)for k in range(m))
 B3,P3=products(3);assert len(B3)==10*m
 # common G's all path, same scalar on Omega. constraints on G row-major 3m.
 rows=[]
 def constr(P,R):
  for j in range(3):
   for k in range(j+1,3):
    rows.append((R<<(m*j)if P>>k&1 else 0)^(R<<(m*k)if P>>j&1 else 0))
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1)
  for P,R in [(p,x),(q,y),(p^q,x^y)]:
   if P:constr(P,R)
  # both p,q parallel and p+q nonzero imply shared h.
 G=null(rows,3*m);n=len(G);assert n==h2
 # transport scalar h_t from G
 H=[]
 for g in G:
  h=[]
  for p,q,x,y in Om:
   i=next(i for i in range(3)if p>>i&1)
   h.append(((g>>(m*i)&((1<<m)-1))&x).bit_count()%2)
  H.append(sum(x<<i for i,x in enumerate(h)))
 assert brank(H)==n
 normals=[cross(p,q)for p,q,x,y in Om]
 N=[sum((p>>i&1)<<j for j,p in enumerate(normals))for i in range(3)]
 assert brank(h&z for h in H for z in N)==3*n
 R=[g>>(m*i)&((1<<m)-1)for g in G for i in range(3)]
 assert brank(R)==3*n
 # linear syzygies cross kernel
 def sp(v,i):
  rows=[v>>(m*j)&((1<<m)-1)for j in range(3)]
  return sum(rows[j]<<(m*k)for j in range(3)for k in range(3)if cross(1<<i,1<<j)&(1<<k))
 E=Bker([sum(red(sp(1<<j,i),D)<<(3*m*i)for i in range(3))for j in range(3*m)])
 e=len(E);assert n==3*kap+e
 Rrows=R[:];Z=null(R,m);z=len(Z)
 TD=[ten(1<<i,u,m)for i in range(3)for u in Z]
 d=len(D)+len(TD)-brank(D+TD);assert d==2*z-kap
 # actual rank H* (span h values at each point)
 # get h_t across all nonzero paths from G coordinate evaluation (all complete H).
 Hp=[[]for p in range(7)]
 for a,b,c in T:
  p=sum((a>>(2*i)&1)<<i for i in range(3));q=sum((a>>(2*i+1)&1)<<i for i in range(3));x=b>>m;y=b&((1<<m)-1)
  for P,R in [(p,x),(q,y),(p^q,x^y)]:
   if not P:continue
   j=next(j for j in range(3)if P>>j&1)
   h=sum((((g>>(m*j)&((1<<m)-1))&R).bit_count()%2)<<i for i,g in enumerate(G))
   Hp[P-1].append(h)
 Hperp=[v for S in Hp for v in null(S,n)]
 a=n-brank(Hperp)
 assert e>=a-d and a>=z-3*d
 # residual subspace D explicitly, by quotient mapping of V⊗Z.
 KD=Bker([red(v,D)for v in TD]);DD=[Blin(TD,k)for k in KD]
 Dloc=[]
 for p0 in range(1,8):
  C=[ten(p0,u,m)for u in Z]
  for k in Bker([red(c,D)for c in C]):Dloc.append(Blin(C,k))
 dl=brank(Dloc);dc=d-dl
 assert e>=a-dc
 UD=brank(v>>(i*m)&((1<<m)-1)for v in DD for i in range(3));assert a>=z-UD
 # residual alternating syzygies
 ED=brank([Blin(E,k)for k in Bker([sum((((x>>(i*m)&((1<<m)-1))&y).bit_count()%2)<<(len(Rrows)*i+j)for i in range(3)for j,y in enumerate(Rrows))for x in E])])
 assert e>=a-dc+ED
 assert m>=11*kap-dl-10*dc+3*ED
 print('local/nonlocal residual, coefficient rank, residual syzygies',dl,dc,UD,ED)
 print(tag,'m,r,Omega,kappa,n,e,z,d,a',m,r,o,kap,n,e,z,d,a,'Hilbert',m,3*m-len(D),h2,0)
T=[tuple(mask(t[k])for k in ('u','v','w'))for t in json.load(open('s0.json'))]
test(T,16,'actual79')
TT,m=moving();test(TT,m,'nonminimal121')
i=next(i for i,(a,b,c) in enumerate(T)if cross(sum((a>>(2*j)&1)<<j for j in range(3)),sum((a>>(2*j+1)&1)<<j for j in range(3))))
test(T+[T[i],T[i]],16,'duplicate81')
import sys;from framebase import gadget
test(gadget(T,16),16,'gadget86')
# true direct sums of straff block with independent widths (lift B and C by row).
def embed(term,m,M,offset):
 a,b,c=term
 bb=sum(((b>>(j*m+k))&1)<<(j*M+k+offset)for j in range(2)for k in range(m))
 cc=sum(((c>>(i*m+k))&1)<<(i*M+k+offset)for i in range(3)for k in range(m))
 return a,bb,cc
U=[embed(x,16,32,z)for z in (0,16)for x in T]
test(U,32,'direct sum two79')
