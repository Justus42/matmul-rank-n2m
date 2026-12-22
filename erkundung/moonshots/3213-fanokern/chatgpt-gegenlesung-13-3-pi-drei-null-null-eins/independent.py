"""Independent normal-price test, via annihilators in M/<alpha>.
No original Gaussian elimination or C implementation used.
"""
from itertools import product
from collections import Counter

def parity(x): return x.bit_count() & 1

# Every XOR-closed subset containing zero in F2^3, independently enumerate
# 128 possible subsets of the seven nonzero points.
spaces=[]
for mask in range(1,256,2):
    vs=[v for v in range(8) if mask>>v&1]
    if all(mask>>(a^b)&1 for a in vs for b in vs):
        d=len(vs).bit_length()-1
        assert 1<<d == len(vs)
        spaces.append((d,vs))
assert len(spaces)==16
print("subspace dimensions:", sorted(Counter(d for d,_ in spaces).items()))

# For T: F2^3 -> A, annihilate P^perp tensor N iff T(N) subset <P>.
# Record all maps T, INCLUDING T=0, as bits of one integer.
maps=[tuple(((a if v&1 else 0)^(b if v&2 else 0)^(c if v&4 else 0))
            for v in range(8)) for c,b,a in product(range(8),repeat=3)]
assert maps[0]==(0,)*8
allowed=[[(d,sum(1<<i for i,T in enumerate(maps) if all(T[v] in (0,p) for v in vs)),tuple(vs)) for d,vs in spaces] for p in range(1,8)]
counts=Counter()
witness=None
def visit(i,budget,ann,chosen):
    global witness
    if i==7:
        if budget: return
        counts["all"]+=1
        if ann==1:
            counts["full"]+=1
            if witness is None: witness=chosen
        return
    for d,mask,vs in allowed[i]:
        if d<=budget:
            visit(i+1,budget-d,ann&mask,chosen+(vs,))
# If dim Ubar<=5, common intersection must be zero (else dim >=6).
# Thus dim Ubar = sum of dimensions. Test all budgets <=5.
for d in range(6):
    counts.clear()
    visit(0,d,(1<<512)-1,())
    print(f"quotient dimension sum {d}: {counts['all']} tuples; {counts['full']} full normal quotient")
    assert counts["full"]==(192864 if d==5 else 0)
print("first witness (subspaces in F2^3, P=1,...,7):",witness)
# Test Fano relation by enumerating every subset of 7 squares as 9-bit words
squares=[sum(1<<(3*i+j) for i in range(3) for j in range(3) if p>>i&1 and p>>j&1) for p in range(1,8)]
rels=[]
for m in range(128):
    y=0
    for i,x in enumerate(squares):
        if m>>i&1: y^=x
    if y==0: rels.append(m)
assert rels==[0,127]
print("Fano square relations:",rels)
# Lemma K lower bounds derived by independent class budget.
rows=[(a,b,22-a-b) for a in range(23) for b in range(23-a)
      if 2*a+6>=16 and 2*b+1>=16 and 2*(22-a-b)+1>=16]
print("class splits:",rows)
assert rows==[(5,8,9),(5,9,8),(6,8,8)]
for flags in [(1,0),(0,1),(1,1)]:
    surv=[r for r in rows if all(not f or r[c+1]>=10 for c,f in enumerate(flags))]
    print("nonzero collision pattern",flags,"left",len(surv))
    assert not surv
