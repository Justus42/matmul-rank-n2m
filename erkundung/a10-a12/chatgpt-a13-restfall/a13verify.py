from itertools import permutations, combinations
from collections import Counter

def reduce(B, v):
    for i in sorted(B, reverse=True):
        if (v >> i) & 1:
            v ^= B[i]
    return v

def add(B, v):
    v = reduce(B, v)
    if v:
        B[v.bit_length()-1] = v
    return bool(v)

def basis(vals):
    B = {}
    for v in vals:
        add(B,v)
    return B

def xs(vals):
    v = 0
    for z in vals:
        v ^= z
    return v

def ten(p,v,n):
    return xs(v << (j*n) for j in range(3) if (p>>j)&1)

def tensor_data(F, V, n):
    B = basis(ten(p,V[t][c],n) for t,f in enumerate(F)
              for c,p in enumerate(f))
    d = len(B)
    nc = sum(add(B,ten(f[1],V[t][0],n)) for t,f in enumerate(F))
    return d,nc

lines = sorted({tuple(sorted((p,q,p^q)))
                for p,q in combinations(range(1,8),2)})
frames = [p for L in lines for p in permutations(L)]
counts, profiles = Counter(), Counter()
for H in [(1,2,3),(1,2,4)]:
    cand = [f for f in frames if f[0] in H]
    assert len(cand) == 18
    for N in range(6,15):
        for F in combinations(cand,N):
            if len({tuple(sorted(f)) for f in F}) < 6:
                continue
            G = {}
            for t,f in enumerate(F):
                for c,p in enumerate(f):
                    G.setdefault((c,p),[]).append(t)
            S = tuple(sum(c==i for c,p in G) for i in range(3))
            if min(map(len,G.values()))<2 or S[0]!=3 or S[2]>6 or sum(S)>N+2:
                continue
            counts[H,'Opus'] += 1
            if N>11:
                counts[H,'N>11'] += 1
                continue
            raw = lambda t,c: (1,2,3)[c] << (2*t)
            Q = basis(xs(raw(t,c) for t in g) for (c,p),g in G.items())
            coords = [i for i in range(2*N) if i not in Q]
            n = len(coords)
            def dense(v):
                v = reduce(Q,v)
                return sum(((v>>j)&1)<<i for i,j in enumerate(coords))
            V = [tuple(dense(raw(t,c)) for c in range(3)) for t in range(N)]
            if tensor_data(F,V,n)[1]!=N:
                counts[H,'universelle Klasse'] += 1
                continue
            if n<N:
                counts[H,'n<N'] += 1
                continue
            assert n in (N,N+1), (H,N,S,n)
            counts[H,'Rahmen im Quotiententest'] += 1
            for u in range(1<<n) if n==N+1 else [0]:
                mask = 1 << (u.bit_length()-1) if u else 0
                R = [tuple(v^u if v&mask else v for v in x) for x in V]
                dims = {(c,p):len(basis(R[t][c] for t in g))
                        for (c,p),g in G.items()}
                if any(2*dims[gp]<len(g) for gp,g in G.items()):
                    continue
                if any(dims[c,p]!=len(g)-1 for (c,p),g in G.items() if c==0):
                    continue
                d = tuple(sum(x for (c,p),x in dims.items() if c==i)
                          for i in range(3))
                w = tuple(len(basis(x[c] for x in R)) for c in range(3))
                if d[1]!=w[1] or any(d[i]>(11,7,8)[i] for i in range(3)):
                    continue
                if any(w[i]+14-N<(8,7,8)[i] for i in range(3)):
                    continue
                if tensor_data(F,R,n)!=(sum(d),N):
                    continue
                W = n-bool(u)
                profiles[H,N,W,d,w] += 1

for key,k in sorted(counts.items()):
    print(*key,k)
for (h,N,W,d,w),k in sorted(profiles.items()):
    print(h,N,W,d,w,k)

assert sum(k for (h,key),k in counts.items() if key=='Opus')==208
assert set(N for h,N,W,d,w in profiles)=={9,10,11}
last = 0
for (h,N,W,d,w),k in profiles.items():
    if W + (8-w[0]) + (7-w[1]) < 13:
        continue
    assert (N,W,d,w)==(9,9,(6,5,6),(6,5,6))
    last += k
assert last==5
print("Quotient branch:", last)
