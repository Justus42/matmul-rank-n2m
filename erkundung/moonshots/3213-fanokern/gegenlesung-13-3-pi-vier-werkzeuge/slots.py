"""Transfer §§3-5: own slot model. One slot = right dimension one.
A product (p,q)(x)(x,y) is stored as four blocks (11,12,21,22), each a vector of A=F2^3.
Checks: residue formula (1), independence of the choice of right bits, packet sums,
the key reduction 174/198, the coefficient form C(key), and that elements of V with
vanishing projection (zero left 'virtual keys') add no output class."""
from itertools import product
from common import dot

def prod(p, q, x, y):
    return (p if x else 0, p if y else 0, q if x else 0, q if y else 0)

def add(*gs):
    o = [0, 0, 0, 0]
    for g in gs:
        for i in range(4):
            o[i] ^= g[i]
    return tuple(o)

def path(g):
    return (g[0], g[3], g[0] ^ g[1] ^ g[2] ^ g[3])

def normal(R, S):
    return next(n for n in range(1, 8) if not dot(n, R) and not dot(n, S))

def run(P, Q):
    pts = (P, Q)
    frames = [(R, S) for R in range(1, 8) for S in range(1, 8) if R != S]
    keys = [(p, q, t0, t1) for p in range(1, 8) for q in range(1, 8) if p != q
            for t0 in range(4) for t1 in range(4) if t0 or t1]
    assert len(keys) == 630
    nslot = nchk = nvirt = 0
    for R, S in frames:
        n = normal(R, S)
        plane = {R, S, R ^ S}
        if P in plane and Q in plane:
            continue                       # forbidden slot planes (§3)
        for bits in range(64):
            a = [[bits >> (3 * k + c) & 1 for c in range(3)] for k in range(2)]
            # packet Y per packet k (as in the transfer's normal form)
            Y = [(prod(pts[k], pts[k], a[k][0], a[k][1]),
                  prod(pts[k], 0, a[k][0], a[k][0] ^ a[k][2]),
                  prod(0, pts[k], a[k][1] ^ a[k][2], a[k][1])) for k in range(2)]
            m = []
            for k in range(2):
                s = add(*Y[k])
                assert s[0] == 0 and s[3] == 0 and s[1] == s[2]       # tau(P(x)sum)
                m.append(dot(n, s[2]))
                assert m[k] == dot(n, pts[k]) * (a[k][0] ^ a[k][1] ^ a[k][2])
            pureR = prod(R, R, 0, 1)                # path (0, R, 0)
            pureS = prod(S, 0, 0, 1)                # path (0, 0, S)
            assert path(pureR) == (0, R, 0) and path(pureS) == (0, 0, S)
            nslot += 1
            for p, q, t0, t1 in keys + [(0, 0, 0, t1) for t1 in (1, 2, 3)]:
                ts = (t0, t1, t0 ^ t1)
                tar = [0, 0, 0]
                for c in range(3):
                    for k in range(2):
                        if ts[c] >> k & 1 and a[k][c]:
                            tar[c] ^= pts[k]
                vals = set()
                for x, y in product((0, 1), repeat=2):
                    if p == 0 and (x or y):
                        continue
                    g = prod(p, q, x, y)
                    e = [pc ^ tc for pc, tc in zip(path(g), tar)]
                    if e[0] or e[1] not in (0, R) or e[2] not in (0, S):
                        continue
                    corr = [g]
                    for k in range(2):
                        if t0 >> k & 1:
                            corr.append(Y[k][1])
                        if t1 >> k & 1:
                            corr.append(Y[k][2])
                    if e[1]:
                        corr.append(pureR)
                    if e[2]:
                        corr.append(pureS)
                    r = add(*corr)
                    assert path(r) == (0, 0, 0) and r[1] == r[2]
                    z = dot(n, r[2])
                    # formula (1)
                    f1 = dot(n, q) * x
                    for k in range(2):
                        if t1 >> k & 1:
                            f1 ^= dot(n, pts[k]) * (a[k][1] ^ a[k][2])
                    assert z == f1
                    vals.add(z)
                    nchk += 1
                assert len(vals) <= 1                 # independent of the right bits
                if p == 0 and vals:
                    assert vals == {0}                # virtual key: no output class
                    nvirt += 1
    return nslot, nchk, nvirt

def key_reduction(P, Q):
    pts = (P, Q)
    keep = []
    for p in range(1, 8):
        for q in range(1, 8):
            if p == q:
                continue
            for t0 in range(4):
                for t1 in range(4):
                    if not (t0 or t1):
                        continue
                    ok = True
                    for a10, a20 in product((0, 1), repeat=2):
                        rhs = (pts[0] if t0 & 1 and a10 else 0) ^ (pts[1] if t0 & 2 and a20 else 0)
                        if rhs not in (0, p):
                            ok = False
                    if ok:
                        keep.append((p, q, t0, t1))
    # coefficient form C(key) in A+A and its quotient
    for p, q, t0, t1 in keep:
        x_lin = ((t0 & 1) if P != Q else (t0 & 1), (t0 >> 1 & 1))   # x = t0 . (a10, a20)
        C1 = (P if t1 & 1 else 0) ^ (q if x_lin[0] else 0)
        C2 = (Q if t1 & 2 else 0) ^ (q if x_lin[1] else 0)
        # check against direct evaluation of n(q)x + sum t1k n(P_k) a_k0 on all n, a
        for nn in range(1, 8):
            for a10, a20 in product((0, 1), repeat=2):
                rhs = (P if t0 & 1 and a10 else 0) ^ (Q if t0 & 2 and a20 else 0)
                x = 1 if rhs else 0
                if rhs == 0 and p:
                    x = 0
                z = dot(nn, q) * x ^ (dot(nn, P) * a10 if t1 & 1 else 0) ^ (dot(nn, Q) * a20 if t1 & 2 else 0)
                assert z == dot(nn, C1) * a10 ^ dot(nn, C2) * a20
    return keep

for P, Q, name in ((1, 2, "verschieden"), (1, 1, "gleich")):
    ns, nc, nv = run(P, Q)
    keep = key_reduction(P, Q)
    print(f"{name}: {ns} Slottypen, {nc} Loesungen geprueft (Formel (1), Wahlunabhaengigkeit), "
          f"{nv} zulaessige Nulllinks-Schluessel mit Restwert 0; Schluessel nach §5: {len(keep)}")
assert len(key_reduction(1, 2)) == 174 and len(key_reduction(1, 1)) == 198
