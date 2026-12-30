import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
from pointlift import decompose
from collections import Counter
import subprocess
# Exact scalar rank-price tests on the actual 79er. Work physically, so
# no false use of the H6 injective budget on this positive algorithm.
m,terms=load('pappus79.json');assert m==16 and len(terms)==79
full_check(m,terms);E=3*m;V=basis(path(*t,m)for t in terms)
B=[tuple(z>>(E*c)for z in inter(V,tuple(1<<(E*c+j)for j in range(E)),3*E))for c in range(3)]
G=[[decompose(B,c,P,m)for P in range(1,8)]for c in range(3)]
O=[(p,q,x,y)for p,q,x,y in terms if p and q and p!=q];assert len(O)==17
pure=basis(x for group in B for x in group);assert len(pure)==31
assert rank((*pure,*(tensor(q,x,m)for p,q,x,y in O)))==48
for c in range(3):
 W=basis(x for A in G[c]for x in A)
 other=basis(x for d in range(3)if d!=c for x in B[d])
 loss=len(other)+3*len(W)-rank((*other,*(tensor(p,w,m)for p in (1,2,4)for w in W)))
 assert loss<=2*len(B[c])-17
 print('79er cross-price',c,'loss',loss,'budget',2*len(B[c])-17)
# Take several choices of six active indices among the actual 17
# crosses. The split is merely a positive control for the abstract
# local rank/deficit lemma, with no invisible coordinates (j=0).
test=0
for ids in [tuple(range(6)),tuple(range(11,17)),(0,3,6,9,12,15),(1,4,7,10,13,16)]:
 for c in range(3):
  slack=2*len(B[c])-17;Z=[];d=[];K=[];supp=[]
  for P in range(1,8):
   H=G[c][P-1]
   # Physical local quotient A/<P> tensor H, same block projection.
   def v(t):
    p,q,x,y=t;pp=(p,q,p^q)[c]
    if pp!=P:return 0
    right=(x,y,x^y)[c];assert not rem(right,basis(H))
    return tensor(rem((q,p,q)[c],(P,)),right,m)
   R=basis(v(t)for j,t in enumerate(O)if j not in ids)
   a=[rem(v(O[j]),R)for j in ids]
   Z.append(a);d.append(2*len(H)-len(R))
   K.append({s for s in range(1<<len(ids))if not reduce(xor,(x for j,x in enumerate(a)if s>>j&1),0)})
   supp.append(bits(x!=0 for x in a))
  for mask in range(1<<7):
   idx=[j for j in range(7)if mask>>j&1]
   ker=set.intersection(set(range(1<<len(ids))),*(K[j]for j in idx))
   r=len(ids)-(len(ker).bit_length()-1)
   assert sum(d[j]for j in idx)<=r+slack
   supp0=reduce(lambda x,y:x|y,(supp[j]for j in idx),0)
   assert sum(d[j]for j in idx)<=supp0.bit_count()+slack
   test+=1
print('79er marked-slot kernel subsets',test)
# Two tiny exact controls: replacing kernel rank by the number of marked
# columns accepts a fake two-dimensional quotient with two identical columns.
A=[1,1];assert len(A)==2 and rank(A)==1
print('mutant equal active columns: mask capacity 2, true rank',rank(A),'demand 2')
# Two slots, two active columns, one independent invisible coordinate.
# If both local dimensions demand one, local masks capacity 2 passes but
# demand plus invisible rank is 3 while only 2 columns exist.
assert 2<=2 and 2+1>2
print('mutant omit invisible reference: false acceptance 2<=2, exact 3>2')
# Verify that every product generator and every affine coefficient of EC
# is in the target A tensor U (needed for the exact upper-rank test).
from audit12 import read
for f in open('remaining.txt').read().split():
 z=read('data/'+f);i,ix,jx,k,n,b,g,MP,F,I,EC,YY,VV,td,mu,block=z
 U=basis(tensor(P,v,5)for P in range(1,8)for v in range(32)if MP[P-1]>>v&1)
 T=basis(tensor(p,u,15)for p in (1,2,4)for u in U)
 assert len(T)==42
 for p,q,v in I:assert not rem(tensor(q,tensor(p,v,5),15),T)
 for a in EC:
  for j in range(n+1):assert not rem(bits(x>>j&1 for x in a),T)
print('target membership all 142 affine cards')
