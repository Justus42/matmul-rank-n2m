"""Check the affine K classification and the two-collision kernel cost."""
from itertools import product,combinations
from collections import Counter

def ten(p,k,d=2):return sum(k<<(i*d) for i in range(3) if p>>i&1)
def xor(v):
    a=0
    for x in v:a^=x
    return a
def span(v):
    s={0}
    for x in v:s|={x^a for a in s}
    return s
def rank(v):return len(span(v)).bit_length()-1

P=range(1,8)
squares=[ten(p,p,3) for p in P]
assert rank(squares)==6 and xor(squares)==0
assert all(rank(t)==6 for t in combinations(squares,6))
relations=[v for v in product(range(4),repeat=7)
           if xor(ten(p,k) for p,k in zip(P,v))==0]
affine=set()
for k0,a,b,c in product(range(4),repeat=4):
    affine.add(tuple(k0^(a if p&1 else 0)^(b if p&2 else 0)^(c if p&4 else 0) for p in P))
assert len(relations)==256 and set(relations)==affine
counts=Counter()
for p,q in combinations(P,2):
    for v in relations:
        if not v[p-1] or not v[q-1]:continue
        pure=[k for r,k in zip(P,v) if r not in (p,q) and k]
        if len(set(pure))!=len(pure):continue
        d=rank(ten(r,k) for r,k in zip(P,v))
        if v[p-1]==v[q-1]:
            k=v[p-1]
            assert d==2 and pure==[k] and v[(p^q)-1]==k
            counts["collinear"]+=1
        else:
            assert d==4 and set(pure)=={1,2,3}
            counts["rank2"]+=1
print("Fano squares: rank 6; affine relations",len(relations))
print("cheap classification",sorted(counts.items()))
assert counts=={"collinear":63,"rank2":504}

pairs=Counter()
for p in P:
    for r,s in combinations([q for q in P if q!=p],2):
        for k,h in product(range(1,4),repeat=2):
            u=[ten(p,k),ten(r,k),ten(p,h),ten(s,h)]
            if k==h:
                assert p^r!=p^s
                # Both distinct pure paths over the same K direction.
                assert rank([ten(p^r,k),ten(p^s,k)])==2
                pairs["same_k_forbidden"]+=1
            else:
                assert rank(u)==4
                pairs["distinct_k_cost4"]+=1
            # The pure/nonpure difference at r and s in two full
            # comparisons with equal alpha must be two nonzero K tensors.
            assert rank([ten(r,k),ten(s,h)])==2
            pairs["equal_alpha_cost2"]+=1
print("two comparisons",sorted(pairs.items()))
# Positive local counterprobe: native p=1, unique foreign r=2,
# pure blocker at p+r=3; one comparison is perfectly possible.
B=span([ten(3,1)])
D=span([ten(3,1),ten(1,1)])
support={p for p in P if any(ten(p,k) in D-B for k in (1,2,3))}
assert support=={1,2}
print("positive one-foreign local support",sorted(support))
