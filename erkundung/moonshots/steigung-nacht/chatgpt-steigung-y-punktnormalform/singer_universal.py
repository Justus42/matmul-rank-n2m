from check import *
import sys
from functools import reduce
XOR=lambda xs:reduce(int.__xor__,xs,0)
FR=[(n,t)for n in range(1,8)for t in itertools.permutations([p for p in range(1,8)if not (p&n).bit_count()%2])];O=len(FR);E=[(j,c,P,(1<<(2*j+c))if c<2 else 3<<(2*j))for j,(n,t)in enumerate(FR)for c,P in enumerate(t)];K=[XOR([x for j,c,p,x in E if p==P and c==C])for P in range(1,8)for C in range(3)];W=null(K,2*O);m=len(W);q=lambda x:sum(((x&w).bit_count()%2)<<j for j,w in enumerate(W));D=basis([ten(p,q(x),m)for j,c,p,x in E]);C=[ten(t[0],q(1<<(2*j+1)),m)for j,(n,t)in enumerate(FR)];print('colored universal dim',m,'path',len(D),'class rank',rank(D+C)-len(D))
S=[2,4,3];u=10;R=[];Z=[]
for j,(n,t) in enumerate(FR):
 p,r,s=t;Eqs=[(1<<(3+p-1))^p,(1<<(3+r-1))^Blin(S,r),1<<(3+s-1)]
 for e in Eqs:
  R += [ten(e,q(1<<(2*j+c)),m)for c in range(2)]
 for e in Eqs:Z.append(e<<(u*j))
# D and C live in V⊗(U⊗S), as opposed to U⊗V⊗S.
mm=m*u
def embed0(d,i):return sum(((d>>(k*m))&((1<<m)-1))<<(k*mm+i*m)for k in range(3))
DV=[embed0(d,i)for d in D for i in range(u)];CV=[embed0(c,i)for c in C for i in range(u)];RV=[r<<(k*mm)for k in range(3)for r in basis(R)];B=basis(DV+RV);print('Rrank',rank(R),'D+R',len(B),'class survive',rank(B+CV)-len(B),'expected',O*u-rank(Z))
rel=Bker(B+CV);rels=[h>>len(B)for h in rel];print('class relation dim',len(rels),'raw frame constraints',rank(Z));
# relations among class coefficients (a_f in U); actual independence implies for each f the coefficient image of a_f is zero. This yields new constraints on coefficient covectors per frame, may iterate.

def group_zeros(rs):return [basis((h>>(u*j))&((1<<u)-1)for h in rs)for j in range(O)]
new=group_zeros(rels);print('frame zero dims before/after',Counter(len(basis([(1<<(3+t[0]-1))^t[0],(1<<(3+t[1]-1))^Blin(S,t[1]),1<<(3+t[2]-1)]))for n,t in FR),Counter(map(len,new)))
# Iterative closure: all these evaluated classes zero by class independence, hence each frame now has new kernel constraints. Recompute until stable or all x total class relations.
for step in range(10):
 R=[ten(e,q(1<<(2*j+c)),m)for j,H in enumerate(new)for e in H for c in range(2)];RV=[r<<(k*mm)for k in range(3)for r in basis(R)];B=basis(DV+RV);rel=Bker(B+CV);rels=[h>>len(B)for h in rel];tot=[sum(1<<(u*j+i)for j in range(O))for i in range(u)];totzero=[i for i,v in enumerate(tot)if Bcoords(basis(rels),v)is not None];nxt=group_zeros(rels);print(step,'rankClass',O*u-len(rels),'zeroDims',Counter(map(len,nxt)),'totzero',totzero)
 if sum(map(len,nxt))==sum(map(len,new)):break
 new=nxt
# Saturate all seven point spaces in forced quotient, then all possible line classes.
Rbase=basis(R);Wq=null(Rbase,mm);m2=len(Wq);pr=lambda x:sum(((x&w).bit_count()%2)<<j for j,w in enumerate(Wq))
def pr3(x):return sum(pr((x>>(i*mm))&((1<<mm)-1))<<(i*m2)for i in range(3))
DD=basis(pr3(x)for x in DV);assert len(DD)==len(B)-3*len(Rbase)
def red(x,B):
 for b in sorted(B,reverse=True):
  if x>>(b.bit_length()-1)&1:x^=b
 return x
XP={p:Bker([red(ten(p,1<<i,m2),DD)for i in range(m2)])for p in range(1,8)};CL=[];tr=[]
for n in range(1,8):
 p,q,r=[p for p in range(1,8)if not(p&n).bit_count()%2];a,b,c=[XP[v]for v in [p,q,r]];K=Bker(a+b+c);tr.append(len(K))
 for h in K:CL.append(ten(p,Blin(b,(h>>len(a))&((1<<len(b))-1)),m2))
print('saturated physical width',m2,'D',len(DD),'X_P',[len(x)for x in XP.values()],'Tn',tr,'class span',rank(DD+CL)-len(DD),'target',3*m2-len(DD))
# Explicit parameter/frame coefficient model and defect map on Lambda modulo common sum z.
F=[(n,t,a&511) for ((n,t),K) in zip(FR,new)for a in null(K,u)];O=len(F);t=9;L=[sum(1<<j for j,(n,p,a) in enumerate(F) if a>>i&1)for i in range(t)];assert rank(L)==t
E=[[sum(1<<j for j,(n,P,a) in enumerate(F) if P[c]==p)for c in range(3)]for p in range(1,8)];BB=[basis([l&sum(v)for l in L])for v in E]
def calc(S):return rank(sum(red((l&v[0] if p>>i&1 else 0)^(l&v[1] if Blin(S,p)>>i&1 else 0),b)<<(O*(p-1))for p,(v,b) in enumerate(zip(E,BB),1))for i in range(3)for l in L)
ST=[list(s)for s in itertools.permutations(range(1,8),3)if rank(s)==3 and rank(s[i]^(1<<i)for i in range(3))==3];dist=Counter(calc(s)for s in ST);assert calc(S)==26 and dist=={27:47,26:1};print('Singer error rank',calc(S),'of',27,'distribution',sorted(dist.items()))
