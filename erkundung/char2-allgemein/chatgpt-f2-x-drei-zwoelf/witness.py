import os,sys;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from localblock import *
from satquot import read
from pathlib import Path
def evaluate(v,u):return bits(dot(x,u)for x in v)
def get_witness(fn,k):
 pending=None
 for l in open(fn):
  if l.startswith('WIT'):pending=(int(l.split()[1].split('=')[1]),tuple(map(int,l.split('groups ')[1].split())))
  elif l.startswith('CASE'):
   a=l.split();i,ix,jx=map(int,a[1:4]);d={k:int(v)for k,v in (p.split('=')for p in a[4:a.index('levels')])}
   if d['k']==k and d['pass']:
    assert pending
    return i,ix,jx,*pending
   pending=None
 raise Exception('no witness')
def config(i,ix,jx):
 z,rows=next((z,R)for ii,z,R in byform()if ii==i);ks,ch=rows[ix];b,g=ch[jx]
 _,U,M,S,I,SI,Y,V,bad,K=make(z[1]+1,*z[2:7])
 ok,info=checkclosed(Y,ks,b,g);assert ok
 ts=tuple(tm for tm,tt,r,sig in info);L=Linear();YY,VV=actual_occ(L,Y,V,M,ks);n0=L.n;OO=[occurrences(YY,VV,c,ts[c])for c in range(3)]
 rels=tuple(relation_maps(r,sig,g[c])[0]for c,(r,sig,occ)in enumerate(OO));blocks=[blockdata(L,M,YY,VV,c,ts[c],rel,OO[c])for c,rel in enumerate(rels)];assert L.solve();assert len(L.B)==L.n-n0
 return z,ks,b,g,M,Y,V,ts,rels,L,YY,VV,blocks
# Physical-lift symbolic system, with all coefficient inputs fixed to
# the common witness. Kernel coordinate is retained at every occurrence.
def pureten(P,v):return (*ten(P,v[:5]),v[5])
class Phys(Linear):
 def group(self,c,P,M):
  x=(*self.var(basis(M[P])),self.var((1,),1)[0]);self.F[c][P-1].append(x);return x
def physocc(L0,u,L,YY,VV):
 yy=[]
 for p,q,X in YY:
  xc=[const(evaluate(x,u),15)for x in X];c=0 if not p else 1 if not q else 2
  sh=[0,0,0]
  for j in range(3):
   if j!=c:sh[j]=L.var((1,),1)[0]
  sh[c]=reduce(xor,sh,0)
  yy.append((p,q,tuple((*a,z)for a,z in zip(xc,sh))))
 vv=[]
 for p,q,l,X in VV:
  a,b=[L.var((1,),1)[0]for _ in range(2)]
  vv.append((p,q,l,tuple((*const(evaluate(x,u),15),z)for x,z in zip(X,(a,b,a^b)))))
 return yy,vv
def emitphys(L,M,c,occ,rel):
 r,sig,occ=occ;triv=[];Rmus={}
 for R in PTS:
  d,space,lf=mapforms(r,sig,(R,))
  for z in space:triv.append((R,d,z,lf,L.group(c,R,M)))
 RR=None
 if rel is not None:
  S,z=rel;wd,d,lf=geom(S);mu=[L.group(c,R,M)for R in S];L.equate(*(pureten(R,v)for R,v in zip(S,mu)));RR=(S,z,wd,d,lf,mu)
 for l,P,right in occ:
  alpha=L.group(c,P,M);pieces=[right,pureten(P,alpha)]
  if l:
   for R,d,z,lf,v in triv:
    if P!=R and lf[P][ev(z,l,d)]:pieces.append(pureten(R,v))
   if RR is not None:
    S,z,wd,d,lf,mu=RR;a=lf[P][ev(z,l,d)];pieces.extend(pureten(S[j],v)for j,v in enumerate(mu[:wd])if a>>j&1)
  L.equate(*pieces)
 return None
def lift(i,ix,jx,u):
 z,ks,b,g,M,Y,V,ts,rels,L0,YY,VV,blocks=config(i,ix,jx)
 L=Phys();Yp,Vp=physocc(L0,u,L,YY,VV);OO=[occurrences(Yp,Vp,c,ts[c])for c in range(3)]
 for c in range(3):emitphys(L,M,c,OO[c],rels[c])
 assert L.solve()
 # Fix no extra local kernel direction in this partial witness, and impose
 # directness across colours at each point. All other coefficient values
 # are fixed by the common symbolic equations.
 FG=[[[]for P in PTS]for c in range(3)]
 for c in range(3):
  for P in PTS:
   vals=[L.reduced(x)for x in L.F[c][P-1]];B={}
   for x in vals:
    assert all(v in (0,1)for v in x[:5])
    v=bits(x[:5]);a=x[5]
    while v:
     j=v.bit_length()-1
     if j not in B:B[j]=(v,a);break
     y,b0=B[j];v^=y;a^=b0
    if not v:L.eq.append(a) # require local map linear, no extra kernel
   FG[c][P-1]=list(B.values())
 for P in PTS:
  B={};dep=[]
  for c in range(3):
   for v,a in FG[c][P-1]:
    while v:
     j=v.bit_length()-1
     if j not in B:B[j]=(v,a);break
     y,b0=B[j];v^=y;a^=b0
    if not v:dep.append(a)
  if len(dep)>1:return None
  if dep:L.eq.append(dep[0]^1)
 if not L.solve():return None
 # Try all small affine output patterns of kernel bits that affect
 # the group bases and actual Y/active rights.
 expr=[L.reduced((a,))[0]for W in FG for B in W for v,a in B]
 yv=[L.reduced(x)[-1]for p,q,X in Yp for x in X]+[L.reduced(x)[-1]for p,q,l,X in Vp for x in X]
 aa=expr+yv;cols=[bits(x>>j&1 for x in aa)for j in range(L.n+1)];B=basis(cols[1:])
 # At most 30-ish source bits; search simple single/all small combinations.
 # A witness is sufficient, never use this search for exclusion.
 cand=[0,*B,*(a^b for a,b in combinations(B,2))]
 for pattern in cand:
  v=pattern^cols[0];pos=0;GP=[[[]for P in PTS]for c in range(3)]
  for c in range(3):
   for P in PTS:
    for mu,a in FG[c][P-1]:GP[c][P-1].append(tensor(P,mu,5)|(v>>pos&1)<<15);pos+=1
  Yc=[];Vc=[]
  for p,q,X in Yp:
   R=[]
   for x in X:
    z0=bits(L.reduced(x)[:15]) | (v>>pos&1)<<15;pos+=1;R.append(z0)
   Yc.append((p,q,R[0],R[1]));assert R[0]^R[1]==R[2]
  for p,q,l,X in Vp:
   R=[]
   for x in X:
    z0=bits(L.reduced(x)[:15]) | (v>>pos&1)<<15;pos+=1;R.append(z0)
   Vc.append((p,q,l,R[0],R[1]));assert R[0]^R[1]==R[2]
  try:info=verify(GP,Yc,Vc,b,g,16)
  except AssertionError:continue
  return GP,Yc,Vc,info
 return None
def verify(GP,Y,V,b,g,m):
 # independent from localblock equations: actual path corrections and
 # actual rank relations in the coefficient/physical right space.
 B=[basis(tensor(P,x,m)for P,G in zip(PTS,W)for x in G)for W in GP]
 W=[basis(x for G in W for x in G)for W in GP]
 ds=[sum(rank(G)for G in W)for W in GP]
 assert all(len(B[c])==ds[c]<=b[c] and ds[c]-len(W[c])<=g[c]for c in range(3))
 assert rank(x for a in B for x in a)==sum(map(len,B))
 for P in PTS:
  assert rank(x for c in range(3)for x in GP[c][P-1])==sum(rank(GP[c][P-1])for c in range(3))
 pp=lambda p,q,x,y:(tensor(p,x,m),tensor(q,y,m),tensor(p^q,x^y,m))
 ys=[pp(*y)for y in Y]
 ec=[]
 for p,q,l,x,y in V:
  assert x and y and x!=y
  z=tuple(a^reduce(xor,(ys[j][c]for j in range(2)if l>>j&1),0)for c,a in enumerate(pp(p,q,x,y)))
  assert all(not rem(v,B[c])for c,v in enumerate(z))
  ec.append(tensor(q,x^y,m)^reduce(xor,(tensor(Y[j][1],Y[j][2]^Y[j][3],m)for j in range(2)if l>>j&1),0))
 assert rank((*[v for a in B for v in a],*ec))==sum(map(len,B))+len(ec)
 return ds,tuple(map(len,W)),tuple(map(len,B)),rank(ec)
def coeff_witness(i,ix,jx,u,groups):
 z,ks,b,g,M,Y,V,ts,rels,L,YY,VV,blocks=config(i,ix,jx)
 GP=[[basis(evaluate(L.reduced(x),u)for x in G)for G in W]for W in L.F]
 assert all(span(GP[c][P-1])=={v for v in range(32)if groups[3*(P-1)+c]>>v&1}for c in range(3)for P in PTS)
 # GP are coefficient vectors. Embed each at its left point.
 GP=[[tuple(tensor(P,v,5)for v in G)for P,G in zip(PTS,W)]for W in GP]
 Yc=[(p,q,evaluate(L.reduced(X[0]),u),evaluate(L.reduced(X[1]),u))for p,q,X in YY]
 Vc=[(p,q,l,evaluate(L.reduced(X[0]),u),evaluate(L.reduced(X[1]),u))for p,q,l,X in VV]
 return GP,Yc,Vc,b,g
if __name__=='__main__':
 for k in (1,0):
  i,ix,jx,u,groups=get_witness('gaugeall.txt',k);print('WITNESS',k,i,ix,jx,u)
  if k==1:
   w=lift(i,ix,jx,u)
   if w is None:print('no lift found on this candidate');continue
   GP,Y,V,info=w
   print('PHYSICAL active-only witness',info,'groups',GP,'Y',Y,'active',V)
  else:
   GP,Y,V,b,g=coeff_witness(i,ix,jx,u,groups);info=verify(GP,Y,V,b,g,15);print('INJECTIVE active-only witness',info,'groups',GP,'Y',Y,'active',V)
