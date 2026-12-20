"""Binary linear algebra and exact fractions of polynomials in one variable."""
from collections import Counter
from itertools import product

def mul(a, b):
    value = 0
    while b:
        if b & 1:
            value ^= a
        a <<= 1
        b >>= 1
    return value

def ratio(n, d):
    assert n and d
    # Return the first equivalent pair with degrees at most two.
    return next((a,b) for a,b in product(range(1,8),repeat=2)
                if mul(a,d) == mul(b,n))

def tensor(a,b):
    # Right row indices are ordered by output coordinate, then inner index.
    return sum(1 << (10*i+k) for i in range(6) for k in range(10)
               if a >> i & b >> k & 1)

def rank(rows):
    basis = {}
    for row in rows:
        while row:
            i = row.bit_length()-1
            if i not in basis:
                basis[i] = row
                break
            row ^= basis[i]
    return len(basis)

def pack(values):
    return sum(v << (2*i) for i,v in enumerate(values))

def frames():
    for x,y,z in product(range(4),repeat=3):
        if len({x,y,z}-{0}) >= 2:
            yield x,y,z

def cross(a,b):
    return tuple(mul(a[i],b[j]) ^ mul(a[j],b[i])
                 for i,j in ((1,2),(2,0),(0,1)))

def solve(lhs, rhs):
    # Solve scalar * lhs == rhs for nonzero scalar and nonzero rhs.
    i = next(i for i,v in enumerate(rhs) if v)
    if not lhs[i]:
        return None
    if all(mul(x,rhs[i])==mul(y,lhs[i]) for x,y in zip(lhs,rhs)):
        return ratio(rhs[i],lhs[i])

def e7():
    # The unknowns are the nine entries of a matrix, in row order.
    points = list(product((0,1), repeat=3))[1:]
    ranks = []
    for skip in points:
        rows = [pack_bits([u*v for u in q for v in p])
                for p,q in product(points,repeat=2)
                if p!=skip and sum(u*v for u,v in zip(q,p))%2==0]
        ranks.append(rank(rows))
    # Coefficients of X^T B (X cross X^[2]), indexed by sorted monomials.
    equations = {}
    for i,j in product(range(3),repeat=2):
        k,l = [t for t in range(3) if t!=j]
        for t in (k,l):
            monomial = tuple(sorted((i,k,l,t)))
            equations[monomial] = equations.get(monomial,0) ^ (1<<(3*i+j))
    print("E.7: fixed point ranks",ranks,"quartic rank",rank(equations.values()))
    assert ranks==[8]*7 and rank(equations.values())==8

def pack_bits(values):
    return sum(v<<i for i,v in enumerate(values))

def run():
    frames_list = list(frames())
    assert len(frames_list)==42
    # All projected Y products, including both independent directions at C.
    common = []
    for X,Y,Z in product(range(2),repeat=3):
        if not (X or Y or Z):
            continue
        directions = []
        if (X,Y,Z)==(1,1,0):
            directions.append((1,0,0,0,0))
        if not X:
            directions.append((0,Y,Z,0,0))
        if not Y:
            directions.append((0,0,0,X,Z))
        for w,l,r in product(directions,(1,2),(1,2)):
            common.append(tensor(pack((X*l,Y*l,Z*l)),pack([v*r for v in w])))
    assert len(common)==28
    groups = {}
    for left in frames_list:
        a = pack(left)
        for right in product(range(4),repeat=5):
            j,r,s,t,u = right
            rhs = cross(left,(j,j,0))
            b = cross(left,(0,r,s))
            c = cross(left,(t,0,u))
            if not j:
                if any(right) and not any(b+c):
                    common.append(tensor(a,pack(right)))
                continue
            assert any(rhs)
            f,g = solve(b,rhs),solve(c,rhs)
            if f and g:
                groups.setdefault((f,g),[]).append(tensor(a,pack(right)))
    # With the alternating inner pairing, the target blocks are anti-diagonal.
    targets = [tensor(1<<(2*i),2<<(2*k)) ^ tensor(2<<(2*i),1<<(2*k))
               for i,k in product(range(3),range(5))]
    assert rank(targets)==15
    print("E.8: frames",len(frames_list),"tuples",len(frames_list)*4**5,
          "common products",len(common))
    counts = Counter()
    for rows in [[]]+list(groups.values()):
        base = common + rows
        deficit = rank(base+targets)-rank(base)
        assert deficit>0
        if rows:
            counts[deficit]+=1
        else:
            print("no nonzero j on Omega: deficit",deficit)
    print("pairs",len(groups),"deficits",sorted(counts.items()))
    assert len(groups)==139

e7()
run()
