"""Universal aligned image and rank restrictions on the annihilator of U."""
from collections import Counter
from sys import argv
from active import A, insert, red, xor, tensor, label, sums
from local import equations


def presentation(K, pos, labs):
    groups, rights = [], []
    for c, pts in enumerate(zip(*pos)):
        rows = [[] for _ in range(8)]
        for v in range(1 << len(pos)):
            _, ds = equations(K[c], pts, labs, v)
            err = set(ds) - {0}
            if len(err) <= 1:
                rows[next(iter(err), 0)].append(v)
        common, X = {}, [0]*len(pos)
        for r in range(8):
            B = common.copy() if r else common
            for v in rows[r]:
                if insert(B, v):
                    for i in range(len(pos)):
                        X[i] ^= ((v >> i) & 1) << len(groups)
                    groups.append((c,r))
        rights.append(X)
    # A pure generator has one coefficient, a free one has three.
    vectors, idx = [], 0
    for _, r in groups:
        if r:
            vectors.append([1 << idx if r>>i & 1 else 0 for i in range(3)])
            idx += 1
        else:
            vectors.append([1 << (idx+i) for i in range(3)])
            idx += 3
    assert idx <= 64
    return groups, rights, vectors


def separate(groups, vectors, rel):
    # Only for injective evaluation. Split zero sums at a point by color.
    while True:
        size = len(rel)
        for r in A:
            pivots = {}
            for j, (c,p) in enumerate(groups):
                if p != r:
                    continue
                val = next((x for x in vectors[j] if x), 0)
                parts = [val if c==a else 0 for a in range(3)]
                while val:
                    h = val.bit_length()
                    if h not in pivots:
                        pivots[h] = val,parts
                        break
                    x,y = pivots[h]
                    val ^= x
                    parts = [s^t for s,t in zip(parts,y)]
                else:
                    for x in parts:
                        insert(rel,x)
        if size == len(rel):
            return
        vectors[:] = [[red(rel,x) for x in t] for t in vectors]


def signature_bound(rows,n):
    # Largest subspace of the row space avoiding matrices of rank one.
    basis = {}
    for j in range(192):
        insert(basis, sum((x>>j & 1)<<i for i,x in enumerate(rows)))
    space = {0}
    for v in basis.values():
        space |= {x^v for x in space}
    if n != 6:
        return len(basis)
    good = set()
    for x in space:
        B = {}
        for j in range(3):
            insert(B,(x>>(n*j)) & ((1<<n)-1))
        if len(B)>=2:
            good.add(x)
    levels = {frozenset([0])}
    dim = 0
    while levels:
        larger = set()
        for S in levels:
            for x in good-S:
                coset = {x^y for y in S}
                if coset <= good:
                    larger.add(S | coset)
        if not larger:
            return dim
        dim += 1
        levels = larger


def limit(K,pos,labs,m):
    groups, rights, vectors = presentation(K,pos,labs)

    def evaluate(x):
        return [xor(t[j] for i,t in enumerate(vectors) if x>>i & 1) for j in range(3)]

    rel = {}
    for triple in zip(*rights):
        for x in evaluate(xor(triple)):
            insert(rel,x)
    vectors[:] = [[red(rel,x) for x in t] for t in vectors]
    W = {}
    for t in vectors:
        insert(W, xor(x<<(64*j) for j,x in enumerate(t)))
    rows = []
    for j in range(3):
        V = [tensor(P[1],evaluate(z)[j]) for P,z in zip(pos,rights[2])]
        h = sums(*V[:2])
        rows.extend(red(W,v^h[l]) for v,l in zip(V[2:],labs[2:]))
    bound = signature_bound(rows,len(pos)-2)
    if bound < 15-m:
        return -1
    if bound == 15-m:
        separate(groups,vectors,rel)
        for c, pts in enumerate(zip(*pos)):
            B = {}
            for j,(color,r) in enumerate(groups):
                if c==color:
                    insert(B,outer(r,vectors[j]))
            h = sums(*(outer(pts[i],evaluate(rights[c][i])) for i in (0,1)))
            if any(not red(B,h[l]) and label(K[c],l) for l in (1,2,3)):
                return -2
    return bound


def outer(p,t):
    v = xor(x<<(64*i) for i,x in enumerate(t))
    return xor(v<<(192*i) for i in range(3) if p>>i & 1)


def run(src,dst):
    C = Counter()
    with open(src) as f, open(dst,'w') as out:
        print(next(f).strip(),'codim_max',file=out)
        for line in f:
            m,u,n,b,d,K,key = line.split()
            bound = '-'
            if d=='0,0,0':
                ps = [(tuple(map(int,k[2:])),int(k[0])) for k in key.split(',')]
                ps.sort(key=lambda t: 0 not in t[0])
                i = next(i for i,t in enumerate(ps) if t[1]!=ps[0][1])
                ps[1],ps[i] = ps[i],ps[1]
                h = {0:0,4:4,ps[0][1]:1,ps[1][1]:2,ps[0][1]^ps[1][1]:3}
                pos,labs = zip(*ps)
                bound = limit(tuple(h[int(i)] for i in K.split(',')),pos,
                              tuple(h[l] for l in labs),int(m))
                if bound<0:
                    C[int(m),int(u),bound]+=1
                    continue
            C[int(m),int(u),int(n)]+=1
            print(line.strip(),bound,file=out)
    print('dual (-1 dimension, -2 visibility)',sorted(C.items()))


if __name__=='__main__':
    run(*argv[1:])
