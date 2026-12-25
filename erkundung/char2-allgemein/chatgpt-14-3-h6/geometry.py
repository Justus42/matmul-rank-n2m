"""Small Fano and K computations for the new structural reductions."""
from itertools import product,combinations
from collections import Counter

P=range(1,8)
def span(v):
    s={0}
    for x in v:s|={x^a for a in s}
    return s
def rank(v): return len(span(v)).bit_length()-1
def dot(x,y):return (x&y).bit_count()%2
def normal(plane):return next(n for n in P if all(dot(n,p)==0 for p in plane))
def ten(p,k,d=2):return sum(k<<(d*i) for i in range(3) if p>>i&1)
def xor(v):
    s=0
    for x in v:s^=x
    return s

# All 2-point supports in the two direct colours; at least three
# distinct rank-two active left matrices. The third points are forced.
geom=Counter()
for S,T in product(combinations(P,2),repeat=2):
    a=xor(S);b=xor(T)
    edges=[(p,q,p^q) for p,q in product(S,T) if p!=q]
    for n in (3,4):
        for es in combinations(edges,n):
            U=tuple(sorted({e[2] for e in es}))
            assert len(U)>=2
            if a==b:
                assert all(rank((p,q,a))==rank((es[0][0],es[0][1],a)) for p,q,_ in es)
                k=rank((es[0][0],es[0][1],a))
                if k==2:assert rank([x for e in es for x in e])==2
                else: assert k==3
                geom["same_difference_plane" if k==2 else "same_difference_independent"]+=1
            else:
                assert len(U)==n
                if rank(U)==3:geom["third_spans_A"]+=1;continue
                assert len(U)==3 and len(set(S)&set(T))==1
                F=next(iter(set(S)&set(T)))
                if rank((F,a,b))==2:
                    assert rank([x for e in es for x in e])==2
                    geom["distinct_difference_plane"]+=1
                else:
                    ns=[normal(S),normal(T),normal(U)]
                    assert rank(ns)==3
                    geom["three_independent_normals"]+=1
print("pi1 theta2 geometry",sorted(geom.items()))
# Direct/gap-one point cap, independent quotient enumeration.
bounds={}
for s in range(2,8):
    mx=0
    for loc in combinations(P,s):
        B=[ten(p,1<<i,s) for i,p in enumerate(loc)]
        B.extend(ten(p,(1<<s)-1,s) for p in (1,2,4))
        Z=span(B)
        masks={}
        for p in P:
            for v in range(1,1<<s):
                z=ten(p,v,s)
                if z in Z:continue
                rep=min(z^x for x in Z)
                masks.setdefault(rep,set()).add(p)
        mx=max(mx,max(map(len,masks.values()),default=0))
    bounds[s]=mx
print("gap-one quotient maxima",sorted(bounds.items()))
assert bounds=={2:4,3:3,4:2,5:2,6:2,7:2}
# Cheap comparisons: exhaustive affine K relation classification.
rel=[v for v in product(range(4),repeat=7)
     if xor(ten(p,k) for p,k in zip(P,v))==0]
assert len(rel)==256
cnt=Counter()
for p,q in combinations(P,2):
    for v in rel:
        if not v[p-1] or not v[q-1]:continue
        pure=[k for r,k in zip(P,v) if r not in (p,q) and k]
        if len(pure)!=len(set(pure)):continue
        d=rank(ten(r,k) for r,k in zip(P,v))
        if v[p-1]==v[q-1]:
            k=v[p-1];assert d==2 and pure==[k] and v[(p^q)-1]==k
            cnt["collinear"]+=1
        else:
            assert d==4 and set(pure)=={1,2,3}
            cnt["rank2"]+=1
assert cnt=={"collinear":63,"rank2":504}
print("cheap comparisons",sorted(cnt.items()))
# Saturated four-dimensional K colour with one nonzero label.
# The pure K part has one simple point at most per nonzero K direction.
C=Counter();examples={}
for loc in product(range(8),repeat=3):
    B=span(ten(p,k) for k,p in enumerate(loc,1) if p)
    if any(len([p for p in P if ten(p,k) in B])>1 for k in (1,2,3)):continue
    for z in range(1,64):
        if z in B:continue
        C1={z^x for x in B}
        if z!=min(C1) or len(B|C1)!=16:continue
        mask=tuple(p for p in P if any(ten(p,k) in C1 for k in (1,2,3)))
        if len(mask)>=3:
            typ=(len(mask),rank(mask),rank(B))
            C[typ]+=1;examples[typ]=(loc,z,mask)
print("saturated K large classes",sorted(C.items()))
assert C=={(3,3,3):504,(3,2,3):42}
print("K witness independent",examples[3,3,3])
# Two cheap colours with distinct K directions, native P=1 and R,S
# foreign. The raw local V_K has dimension 3, and f1<=1.
B0=ten(1^2,1)
B1=ten(1^4,2)<<6
v=ten(1,1)^(ten(1,2)<<6)
VK=span((B0,B1,v))
assert rank(VK)==3
for k in (1,2,3):
    eligible=span([ten(p,k)<<(6*c) for c in range(3) for p in (1,2,4)])
    assert rank(VK&eligible)<=1
print("two-cheap K witness: f2=3, f1<=1")
