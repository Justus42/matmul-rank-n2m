exec(open('pencil-gen.py').read().split("if __name__")[0]);from collections import Counter
from functools import reduce
from operator import xor

def rank1cases(m):
 G,sh,pts=transform_model(m);s=len(pts);k=7-s
 fforms=[next(x for x in g if x) for g in G[k:]]
 for p in range(1,8):
  if s==3 and p.bit_count()!=2:continue
  for d in ext(ker([p],3))[1:]:
   a=next(x for x in range(1,8) if not dot(x,p) and x!=d)
   E=[];LL=[]
   for g in G:
    E.append(reduce(xor,(g[i] for i in range(3) if d>>i&1),0));LL.append(reduce(xor,(g[i] for i in range(3) if a>>i&1),0))
   X=ker(E,14);xs=ext(X);M={}
   for x in xs:M.setdefault(sum(dot(z,x)<<i for i,z in enumerate(LL)),x)
   # to avoid loss of rank-one right labels on a point matching a_i, record phi projection as well for cut data; Wp shifts may alter it, but only matching a are invisible.
   Ms={}
   for L,x in M.items():Ms.setdefault(L>>k,[]).append(L)
   for r0,r1 in product(Ms,repeat=2):
    Ls=[((r0>>i)&1)|(((r1>>i)&1)<<1) for i in range(s)]; nz=[l for l in Ls if l]
    if not nz or nz[0]!=1:continue
    if any(l!=1 for l in nz) and next(l for l in nz if l!=1)!=2:continue
    if s==3:
     # p has two nonzero coords. H(v) intersects D3 in all-three-nonzero combination; both matching cuts active, off-p zero.
     if sum(1<<i for i,l in enumerate(Ls) if l)!=p:continue
    S=[]
    for sv in sh:
     z=0
     for i in range(k):
      for j in range(s):
       if sv>>(i*s+j)&1:
        if Ls[j]&1:z^=1<<i
        if Ls[j]&2:z^=1<<(7+i)
     S.append(z)
    SB=basis(S);seen={}
    # The allowed additions preserve the fixed cut and the space of Y pencils.
    v=basis([a^b for a in Ms[r0] for b in Ms[r0][:1]]+[(a^b)<<7 for a in Ms[r1] for b in Ms[r1][:1]])
    assert all(red(z,v)==0 for z in S)
    for l0,l1 in product(Ms[r0],Ms[r1]):
     Z=l0|(l1<<7);q=red(Z,SB);seen.setdefault(q,(l0,l1))
    for Z,(l0,l1) in sorted(seen.items()):yield p,d,tuple(Ls),Z,M[l0],M[l1],sh

if __name__=='__main__':
 mods=[('same',model2(7,7,0,0)),('diff22',model2(3,5,0,0)),('diff23',model2(3,7,0,0)),('D3-3',model3(3,0)),('D3-2-3',model3(2,3)),('D3-2-7',model3(2,7))]
 for name,m in mods:
  cc=list(rank1cases(m));print(name,len(cc),Counter((p,d) for p,d,*_ in cc))

def mul(a,b):
 c=0
 while b:
  if b&1:c^=a
  a<<=1;b>>=1
 return c

def ev(a):return reduce(xor,((1,2,3)[i%3] for i in range(a.bit_length()) if a>>i&1),0)

def Pchoices(L,r,sh):
 k=7-r;LL=[((L>>i)&1)|(((L>>(7+i))&1)<<1) for i in range(7)];LR=LL[k:];
 # normalize P on rankone columns by P->P+l*L; unique reduced reps
 SB=basis(sum(mul(t,l)<<(3*i) for i,l in enumerate(LR)) for t in (1,2))
 # allowed additions of D to complement F preserving L
 eq=[sum(((LR[j]>>t)&1)<<(r*i+j) for j in range(r)) for t in range(2) for i in range(k)]
 adj=ker([sum(dot(e,s)<<j for j,s in enumerate(sh)) for e in eq],len(sh))
 adj=[reduce(xor,(s for j,s in enumerate(sh) if x>>j&1),0) for x in adj]
 for P in range(1<<(3*r)):
  if red(P,SB)!=P:continue
  PR=[(P>>(3*i))&7 for i in range(r)]
  if not all(ev(mul(LR[i],PR[j])^mul(LR[j],PR[i])) for i,j in combinations(range(r),2)):continue
  # quotient complement P by changes of F_i preserving L
  B=[]
  for sv in adj:
   w=0
   for i in range(k):
    z=0
    for j in range(r):
     if sv>>(i*r+j)&1:z^=PR[j]
    w|=z<<(3*i)
   B.append(w)
  b=basis(B); free=[i for i in range(3*k) if i not in b]
  yield P,free

from itertools import combinations
if __name__=='__main__':
 for name,m in mods:
  r=len(m[-1]);N=0;D=Counter()
  for p,d,Ls,L,x,y,sh in rank1cases(m):
   for P,free in Pchoices(L,r,sh):N+=1<<len(free);D[len(free)]+=1
  print(name,'pencil count',N,'free dims',D)
