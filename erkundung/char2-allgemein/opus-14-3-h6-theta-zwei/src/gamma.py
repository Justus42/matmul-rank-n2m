# Scalar families a:(p,q)->F2 on the 42 ordered pairs of distinct nonzero points of F_2^3
# such that (i) for every p and every line L through p, a(p,q)+a(p,p+q) is the same for the
# three lines; (ii) row sums, column sums and sums over p+q=r are constant.
import itertools
P=range(1,8)
pairs=[(p,q) for p in P for q in P if p!=q]
idx={x:i for i,x in enumerate(pairs)}
n=len(pairs)
eqs=[]
def vec(lst):
    v=0
    for x in lst: v^=1<<idx[x]
    return v
# (i)
for p in P:
    lines=[]
    for q in P:
        if q!=p and q<(p^q): lines.append(vec([(p,q),(p,p^q)]))
    for j in range(1,3): eqs.append(lines[0]^lines[j])
# (ii) constant row sums etc: differences
rows=[vec([(p,q) for q in P if q!=p]) for p in P]
cols=[vec([(p,q) for p in P if p!=q]) for q in P]
sums=[vec([(p,q) for (p,q) in pairs if p^q==r]) for r in P]
for fam in (rows,cols,sums):
    for j in range(1,7): eqs.append(fam[0]^fam[j])
# solve: kernel of eqs
def kernel(eqs,n):
    piv={}
    rows=[]
    for e in eqs:
        for b,r in piv.items():
            if e>>b&1: e^=r
        if e:
            b=e.bit_length()-1
            for k in list(piv):
                if piv[k]>>b&1: piv[k]^=e
            piv[b]=e
    free=[i for i in range(n) if i not in piv]
    basis=[]
    for f in free:
        v=1<<f
        for b,r in piv.items():
            if r>>f&1: v|=1<<b
        basis.append(v)
    return basis
B=kernel(eqs,n)
print("dim Gamma_scalar",len(B))
from collections import Counter
W=Counter()
for m in range(1,1<<len(B)):
    v=0
    for i in range(len(B)):
        if m>>i&1: v^=B[i]
    W[bin(v).count('1')]+=1
print(sorted(W.items()))
seen=0
for m in range(1,1<<len(B)):
    v=0
    for i in range(len(B)):
        if m>>i&1: v^=B[i]
    if bin(v).count('1')==6 and seen<4:
        print([pairs[i] for i in range(n) if v>>i&1]); seen+=1
