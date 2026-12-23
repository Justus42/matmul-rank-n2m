from collections import Counter
from functools import reduce
from itertools import product

def basis(v):
    b = {}
    for x in v:
        while x:
            k = x.bit_length()-1
            if k in b:
                x ^= b[k]
            else:
                b[k] = x
                break
    return b

def rank(v):
    return len(basis(v))

def subspaces(n):
    for p in range(1 << n):
        piv = [i for i in range(n) if p >> i & 1]
        pos = [(i,j) for i in piv for j in range(i) if not(p >> j & 1)]
        for bits in range(1 << len(pos)):
            b = [1 << i for i in piv]
            for k,(i,j) in enumerate(pos):
                if bits >> k & 1:
                    b[piv.index(i)] ^= 1 << j
            yield b

def red(x,b):
    for k in sorted(b,reverse=True):
        if x >> k & 1:
            x ^= b[k]
    return x

def val(rows,p):
    return reduce(int.__xor__, [rows[i] for i in range(3) if p >> i & 1], 0)

def dot(x,y):
    return (x & y).bit_count() & 1

def pure(p,l):
    return sum(l << (5*(3*i+j)) for i,j in product(range(3),repeat=2)
               if p >> i & 1 and p >> j & 1)

counts, passed = Counter(), Counter()
total = admissible = checked = 0
for K in subspaces(6):
    total += 1
    counts[len(K)] += 1
    b = basis(K)
    d = 6 - len(b)
    if d > 5:
        continue
    free = [i for i in range(6) if i not in b]
    def comp(x):
        r = red(x,b)
        return sum(((r >> i)&1) << j for j,i in enumerate(free))
    a = [comp(1 << i) for i in range(3)]
    c = [comp(1 << i) for i in range(3,6)]
    if not any(a) or not any(c) or a == c:
        continue
    admissible += 1
    rr = [rank([val(a,p),val(c,p)]) for p in range(1,8)]
    B = 30-sum(rr)+d
    # Independent direct calculation of the span of all binary pure tensors.
    direct = rank(pure(p,l) for p in range(1,8) for l in range(1,32)
                  if not dot(val(a,p),l) and not dot(val(c,p),l))
    assert direct == B
    checked += 1
    if B < 24:
        continue
    ranks = tuple(sorted([rank(a), rank(c), rank([x^y for x,y in zip(a,c)])]))
    passed[d,B,ranks,tuple(sorted(rr))] += 1
    assert (ranks == (1,1,1) or ranks == (1,1,2))
    if ranks == (1,1,2):
        assert B == 24 and d == 2

assert total == 2825
print("Unterraeume F2^6:", total, sorted(counts.items()))
print("Unabhaengige Relationspaare:", admissible)
print("Direkte Spannkontrollen:", checked)
for key,num in sorted(passed.items()):
    print(key, num)

# Fano-Quadriken have exactly one relation with all seven coefficients 1.
qs = [pure(p,1) for p in range(1,8)]
assert rank(qs) == 6 and reduce(int.__xor__, qs) == 0
print("Fano-Quadrik: Rang 6, einzige Relation alle sieben.")
# The three homogeneous quadrics with two distinct binary projective roots:
quadrics = [q for q in range(1,8) if sum(
    ((q&1)*x ^ ((q>>1)&1)*x*y ^ ((q>>2)&1)*y)==0
    for x,y in [(1,0),(0,1),(1,1)]) == 2]
assert quadrics == [2,3,6]
print("Quadriken mit zwei binaeren Wurzeln:", quadrics)
