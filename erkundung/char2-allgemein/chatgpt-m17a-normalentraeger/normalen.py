from itertools import permutations, combinations
from collections import Counter
from profile_m17 import aux_tuples

def mul(a,b):
    v=0
    while b:
        if b&1:v^=a
        a<<=1;b>>=1
    return v

def unequal(a,b):
    return mul(a[0],b[1])!=mul(a[1],b[0])

def dots(f):
    return (f&1)^((f&2))^((f&4)<<1) # 1, t, t^3

def cross(x,y):
    return sum(int(bool(x&(1<<i))*bool(y&(1<<j)) ^
                   bool(x&(1<<j))*bool(y&(1<<i)))<<k
               for k,(i,j) in enumerate(((1,2),(2,0),(0,1))))

A=list(permutations(range(1,8),2))
assert len(A)==42
# Fixed generic subfamily ell=(1,t,t^3), inner basis unchanged.
b=[(dots(y),dots(x)) for x,y in A]
assert all(a and c for a,c in b)
assert all(unequal(x,y) for x,y in combinations(b,2))
assert len({cross(x,y) for x,y in A})==7
print('b0 distinguishes all',len(A),'ordered frames;','comparisons',len(list(combinations(b,2))))
C=[]
for N in range(1,8):
    n0,n1,n2=[N>>i&1 for i in range(3)]
    p=n2^(n0<<3);q=(n1^(n0<<1))^(p<<7)
    assert q
    C.append((p,q))
assert all(unequal(x,y) for x,y in combinations(C,2))
print('normal ratios distinguish all seven Fano lines; comparisons',len(list(combinations(C,2))))
rows=list(aux_tuples(17,83,(5,0,1,0,0,7,2),2,0,15,26))
assert len(rows)==56
remaining=[t for t in rows if t[8]!=2 or t[5]!=4-t[11]]
k=lambda t:(t[8],t[5],t[6],t[11])
print('all aux tuples',len(rows),'removed',len(rows)-len(remaining))
print('u=2 before',sum(t[8]==2 for t in rows),'after',sum(t[8]==2 for t in remaining))
print('removed (u,B,R,a_b) counts',sorted(Counter(k(t) for t in rows if t not in remaining).items()))
print('u=2 remaining (u,B,R,a_b) counts',sorted(Counter(k(t) for t in remaining if t[8]==2).items()))
assert [len(rows)-len(remaining),sum(t[8]==2 for t in remaining)]==[6,20]
