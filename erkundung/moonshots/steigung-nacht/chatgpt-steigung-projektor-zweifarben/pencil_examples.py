"""Independent abstract pencil checks, no Brent claims."""
from check import *
from defect import polyker
# 1 constant, 1 index-1 block [s t], one irreducible block
A=[0,1,0,2,4];B=[0,0,1,4,6]
# irreducible 2x2 det s²+st+t²
def scan(A,B):
 n=len(A);w=max(1,max((a.bit_length()for a in A+B),default=1))
 X=[gfker([bits(a,w)^sc(bits(b,w),u) for a,b in zip(A,B)])for u in [2,3]]
 J=gf_rank(X[0]+X[1]);H=[len(polyker(A,B,j))for j in range(6)]
 return len(X[0]),len(X[1]),J,H
q,p,J,H=scan(A,B)
assert (q,p,J,H)==(3,3,5,[1,3,5,7,9,11])
print('full two-fibre span: q4=3, qgen=2, all indices <=1')
# counterexample when span missing: one index-three block
A2=A+[8,16,32,0];B2=B+[0,8,16,32]
q,p,J,H=scan(A2,B2)
assert (q,p,J,H)==(4,4,7,[1,3,5,8,11,14])
assert J<len(A2)
print('missing two-fibre span: degree-three channel survives; q4=4 qgen=3 codim=2')
# rank-defect order proof stress: homogeneous 2x2 matrix with three binary
# ranks 1,1,2, generic rank2, sum=4 (sharp). Mat diag(s,t).
assert rank([1,0])==1 and rank([0,2])==1 and rank([1,2])==2
print('three binary rank sum >= 2 generic rank: sharp 1,1,2')
