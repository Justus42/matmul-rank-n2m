"""Point directness at k = 4 (alpha = 0 case)."""
# alpha = 0 case of point directness for k = 4: affine maps p -> d + J p into K = F2^4,
# nonzero values pairwise distinct, not identically zero; minimal tensor rank - right rank.
from itertools import product
def rank(vs):
    piv={}
    for v in vs:
        while v:
            b=v.bit_length()-1
            if b in piv:v^=piv[b]
            else:piv[b]=v;break
    return len(piv)
pts=range(1,8)
best=None;cnt=0
for J in product(range(16),repeat=3):
    for d in range(16):
        val={p:d^(J[0] if p&1 else 0)^(J[1] if p&2 else 0)^(J[2] if p&4 else 0) for p in pts}
        nz=[v for v in val.values() if v]
        if not nz or len(set(nz))!=len(nz):continue
        cnt+=1
        T=[sum(((val[p]<<(4*j)) if p>>j&1 else 0) for j in range(3)) for p in pts]
        g=rank(T)-rank(list(val.values()))
        best=g if best is None else min(best,g)
print('maps',cnt,'min excess',best)
