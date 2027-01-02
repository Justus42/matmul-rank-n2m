"""A pointwise Fano model refuting a tempting constant-part estimate."""
from fano import *
G=[{0,1,4,5},{0,16,3,19},{0,59,48,11},{0,24,22,14},{0,56,62,6},{0,18,58,40},{0,8,10,2}]
assert all(len(S)==4 and all(x^y in S for x in S for y in S)for S in G)
assert all(G[i]&G[j]=={0}for i in range(7)for j in range(i))
cols=[];vals=[]
for p,S in enumerate(G,1):
 for x in basis(S):
  cols.append(tensor(p,x,6));vals.append(x)
D=basis(cols);r=len(D);w=rank(vals)
beta=rank([a^(x<<18)for a,x in zip(cols,vals)])-r
assert (r,w,beta)==(11,6,3) and r-w<2*beta
cnt=0
for U in allspaces(6):
 j=len(U).bit_length()-1
 if not j:continue
 T=basis(tensor(1<<p,x,6)for p in range(3)for x in basis(U))
 d=len(D)+len(T)-rank(D+T)
 assert 11*d<21*j
 cnt+=1
print("pairwise disjoint Fano planes, r,w,beta",r,w,beta)
print("counterexample r-w<2beta; all nonzero subspaces tested",cnt,"satisfy strict 21/11 density")
