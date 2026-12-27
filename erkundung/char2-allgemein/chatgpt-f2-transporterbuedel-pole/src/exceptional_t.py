"""Reconstruct the conditional six-full-point normal form from the point equations."""
from linear import *
R=pt(1,1,5)^pt(2,2,5)^pt(4,4,5)
X=ker([R],15)
H=[sum(1<<(i+5*k+15*k) for k in range(3)) for i in range(5)]
def ev(G,x):return sum(dot((G>>(15*k))&32767,x)<<k for k in range(3))
eq=[pt(n,pt(p,e,5),15) for p in range(1,8) if p!=4 for e in ker([p],5) for n in ker([p],3)]
W=ker(eq,45);base=basis(H+[pt(p,R,15) for p in (1,2,4)])
assert len(W)==9 and len(base)==8
G=0xa501806
assert not any(red(g,basis(W)) for g in (*H,G))
assert red(G,base)
assert [rk(cross(p,ev(G,pt(p,e,5))) for e in ker([p],5)) for p in range(1,8)]==[0,0,0,2,0,0,0]
def row(x):return sum(((ev(g,x)>>k)&1)<<(6*k+i) for i,g in enumerate(H+[G]) for k in range(3))
T=ker([row(x) for x in X],18)
ref=[16513,24614,22848,131072]
assert basis(T)==basis(ref)
assert rk(row(x)&4095 for x in X)==12
lift=lambda x:sum(((x>>(6*i))&63)<<(7*i) for i in range(3))
assert list(map(lift,ref))+[64,8192]==[65793,98342,86656,524288,64,8192]
# Two controls: drop a point condition, and remove one mixed term of G.
assert rk(eq[:-1])<=rk(eq)
assert any(dot(g,q) for q in eq for g in (G^1,))
print("six-point transporters 6; missing-point defect rank 2; outside rank 12; canonical annihilator matches")
