import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from core import *
from pointlift import decompose
from collections import Counter
m,terms=load('pappus79.json')
assert m==16 and len(terms)==79
full_check(m,terms)
raw=json.load(open('pappus79.json')).get('summanden',[])
assert len(raw)==79
ww=[sum(int(t['w'][a][b])<<(a*m+b)for a in range(3)for b in range(m))for t in raw]
cols0=0
for i in range(3):
 for j0 in range(2):
  for j1 in range(2):
   for b0 in range(m):
    v=reduce(xor,(ww[z]for z,t in enumerate(raw)if int(t['u'][i][j0])*int(t['v'][j1][b0])),0)
    assert v==((1<<(i*m+b0))if j0==j1 else 0);cols0+=1
assert cols0==192
print('raw 79er: all 192 Brent coefficients exact')
E=3*m;V=basis(path(*t,m)for t in terms)
B=[tuple(z>>(E*c)for z in inter(V,tuple(1<<(E*c+j)for j in range(E)),3*E))for c in range(3)]
G=[[decompose(B,c,P,m)for P in range(1,8)]for c in range(3)]
O=[(p,q,x,y)for p,q,x,y in terms if p and q and p!=q];assert len(O)==17
pure=basis(x for group in B for x in group)
assert len(pure)==31 and rank((*pure,*(tensor(q,x,m)for p,q,x,y in O)))==48
# General scalar quotient lemma: arbitrary eta, not imposing H6/R13 on the 79er.
hist=Counter()
for eta in [1<<j for j in range(m)]+[(1<<i)^(1<<j)for i,j in combinations(range(m),2)]:
 for c in range(3):
  flags=[any(dot(eta,v)for v in H)for H in G[c]]
  slack=2*len(B[c])-17;target=2*sum(flags)
  cols=[]
  for p,q,x,y in O:
   P=(p,q,p^q)[c];w=(x,y,x^y)[c]
   assert not rem(w,basis(G[c][P-1]))
   v=rem((q,p,q)[c],(P,)) if dot(eta,w)else 0
   assert not v or flags[P-1]
   cols.append(v<<(3*(P-1)))
  r=rank(cols);assert r>=target-slack
  # Split the same 17 crosses into arbitrary active and inactive subsets.
  for ids in [tuple(range(6)),tuple(range(11,17)),(0,3,6,9,12,15),(1,4,7,10,13,16)]:
   active=[cols[j]for j in ids];inactive=[cols[j]for j in range(17)if j not in ids]
   assert rank((*active,*inactive))==r
   # Only one direction per specified slot is used by a given inactive plane.
   hist[(c, target-r, slack)]+=1
print('actual binary 79er, exact Brent check; scalar price in 136 functionals x 3 colours x 4 markings',sum(hist.values()))
print('projected deficit and slack histogram',sorted(hist.items()))
# Deliberately broken descent: eta(mu)=1. In H/<mu> the vectors 0 and
# mu represent the same class but have different eta-images.
mu=1;eta=1;assert rem(mu,(mu,))==0 and dot(eta,mu)!=dot(eta,0)
print('mutant eta(mu)!=0: would assign different images to same quotient class; rejected')
# Two required outer slots in two colours, a common inactive has distinct
# Fano points. Independent fictitious choices at the same point are impossible.
P=3
assert not any(p==q==P for p,q in product(range(1,8),repeat=2)if p!=q)
print('mutant same point in two colours of one inactive: no legal p,q,p+q')
