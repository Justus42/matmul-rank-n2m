# Independent counter-check of the degree filter, chatgpt-c12-nr1-rest.md section 2 (local.py).
# For every binary subspace D of P1^perp x P2^perp (coefficient pairs of (G1,G2)):
#  * a frame (alpha,beta) with labels (l1,l2) is compatible iff for every d in D
#    (c1 G1 + c2 G2, d1 G1 + d2 G2) lies in {(alpha x e, beta x e) : e in F2^3};
#  * for every nonzero binary combination of the atom lifts, the left factors on its
#    support (atom points as constants, compatible frames as alpha + z beta) must span K^3.
# Unlike local.py no independence prefilter is applied (more permissive).
# Determinants over F2(z) have degree <= 3; they are evaluated at a generator of GF(2^13).
from itertools import product, combinations
P=(1<<13)|(1<<4)|(1<<3)|(1<<1)|1
def gm(a,b):
    r=0
    while b:
        if b&1:r^=a
        b>>=1;a<<=1
        if a>>13&1:a^=P
    return r
AL=2
def vec(v):return [(v>>i)&1 for i in range(3)]
def cr(u,v):return ((u[1]&v[2])^(u[2]&v[1]),(u[2]&v[0])^(u[0]&v[2]),(u[0]&v[1])^(u[1]&v[0]))
def det3(c):
    (a,b,c_)=c
    def m(x,y):return gm(x,y)
    return m(a[0],m(b[1],c_[2])^m(b[2],c_[1]))^m(a[1],m(b[0],c_[2])^m(b[2],c_[0]))^m(a[2],m(b[0],c_[1])^m(b[1],c_[0]))
def kvec(a,b):  # a + z b at z=alpha
    A,B=vec(a),vec(b);return [A[i]^(AL if B[i] else 0) for i in range(3)]
def spans(cols):
    cols=list({tuple(c) for c in cols})
    return any(det3(t) for t in combinations(cols,3))
def perp(p):return [x for x in range(1,8) if bin(x&p).count('1')%2==0]
def subspaces(n):
    # all subspaces of F2^n as frozensets, via closure
    S={frozenset([0])};frontier=[frozenset([0])]
    while frontier:
        nf=[]
        for s in frontier:
            for v in range(1,1<<n):
                if v in s:continue
                t=frozenset(s|{x^v for x in s})
                if t not in S:S.add(t);nf.append(t)
        frontier=nf
    return S
SUB=subspaces(4);assert len(SUB)==67
def run(same,kinds):
    P1=1;P2=1 if same else 2
    b1=perp(P1)[:2];b2=perp(P2)[:2]
    def G(d):  # d in F2^4 -> (G1 coeff, G2 coeff)
        g1=(b1[0] if d&1 else 0)^(b1[1] if d&2 else 0)
        g2=(b2[0] if d&4 else 0)^(b2[1] if d&8 else 0)
        return vec(g1),vec(g2)
    def labels(kind,color):
        return [(0,0),(1,0),(0,1),(1,1)] if kind=='t' else [(0,0),color]
    colors=[(1,0),(0,1)] if kinds==('s','s') else [None,(1,0)] if kinds==('t','s') else [None,None]
    L1=labels(kinds[0],colors[0]);L2=labels(kinds[1],colors[1])
    frames=[(a,b) for a in range(1,8) for b in range(1,8) if a!=b]
    img={}
    for a,b in frames:
        img[(a,b)]={(cr(vec(a),vec(e)),cr(vec(b),vec(e))) for e in range(8)}
    duals=[(t1,t2) for t1 in (range(4) if kinds[0]=='t' else range(2)) for t2 in (range(4) if kinds[1]=='t' else range(2)) if (t1,t2)!=(0,0)]
    def val(kind,t,l):
        if kind=='t':return ((t&1)&l[0])^((t>>1&1)&l[1])
        return t&(1 if l!=(0,0) else 0)
    res={}
    for D in SUB:
        if D==frozenset([0]):continue
        dim=len(D).bit_length()-1
        good=[]
        for (a,b) in frames:
            for l1 in L1:
                for l2 in L2:
                    if l1==(0,0) and l2==(0,0):continue
                    ok=True
                    for d in D:
                        g1,g2=G(d)
                        u=tuple((l1[0]&g1[i])^(l2[0]&g2[i]) for i in range(3))
                        w=tuple((l1[1]&g1[i])^(l2[1]&g2[i]) for i in range(3))
                        if (u,w) not in img[(a,b)]:ok=False;break
                    if ok:good.append((a,b,l1,l2))
        alive=True
        for t1,t2 in duals:
            cols=[]
            if t1:cols.append(kvec(P1,0))
            if t2:cols.append(kvec(P2,0))
            for a,b,l1,l2 in good:
                if val(kinds[0],t1,l1)^val(kinds[1],t2,l2):cols.append(kvec(a,b))
            if not spans(cols):alive=False;break
        if alive:res[dim]=res.get(dim,0)+1
    return res
for kinds in [('s','s'),('t','s'),('t','t')]:
    for same in (1,0):
        print(kinds,'same point' if same else 'distinct points',dict(sorted(run(same,kinds).items())))
