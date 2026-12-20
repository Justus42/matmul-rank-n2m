#!/usr/bin/env python3
"""X-ray of a <3,2,m> decomposition in the invariant language of the report
fable-a10-nichtinzidenz.md: graph space G, point blocks, defect space,
incidence of the rank-two places.

Usage: python3 labor.py FILE.json [PRIME] [SEED]
The file is read over Q or GF(q) (prime q) and reduced modulo PRIME
(default: the ring's own prime, or 1000003 for Q).
"""
import json, random, sys
from linalg import Field, tensor, cross, frac_mod


def load(fn, p):
    d = json.load(open(fn))
    m = d["m"]
    terms = []
    for t in d["products"]:
        u = [[frac_mod(x, p) for x in r] for r in t["u"]]
        v = [[frac_mod(x, p) for x in r] for r in t["v"]]
        w = [[frac_mod(x, p) for x in r] for r in t["w"]]
        a = [u[i][0] for i in range(3)]
        b = [u[i][1] for i in range(3)]
        terms.append((a, b, v[0], v[1], w))
    return m, terms, d.get("ring")


def brent_ok(m, terms, p):
    # sum_t u[i][j] v[l][k] w[x][y] = [i=x][k=y][j=l]
    for i in range(3):
        for j in range(2):
            for l in range(2):
                for k in range(m):
                    for x in range(3):
                        for y in range(m):
                            s = 0
                            for (a, b, pp, q, w) in terms:
                                s += (a, b)[j][i] * (pp, q)[l][k] * w[x][y]
                            if s % p != (1 if (i == x and k == y and j == l) else 0):
                                return False
    return True


def analyse(fn, p=None, seed=1, verbose=True):
    ring = json.load(open(fn)).get("ring", "Q")
    if p is None:
        p = 1000003 if ring == "Q" else int(ring[3:-1])
    F = Field(p)
    m, terms, ring = load(fn, p)
    r = len(terms)
    out = {}
    rng = random.Random(seed)
    # generic change of the middle basis: (a b) -> (a b) g, (p;q) -> g^{-1} (p;q)
    while True:
        g = [[rng.randrange(p) for _ in range(2)] for _ in range(2)]
        det = (g[0][0] * g[1][1] - g[0][1] * g[1][0]) % p
        if det:
            break
    gi = [[g[1][1] * F.inv(det) % p, -g[0][1] * F.inv(det) % p],
          [-g[1][0] * F.inv(det) % p, g[0][0] * F.inv(det) % p]]
    # generic normalising functional f on A
    f = [rng.randrange(1, p) for _ in range(3)]
    T = []
    for (a, b, pp, q, w) in terms:
        a2 = [(a[i] * g[0][0] + b[i] * g[1][0]) % p for i in range(3)]
        b2 = [(a[i] * g[0][1] + b[i] * g[1][1]) % p for i in range(3)]
        p2 = [(gi[0][0] * pp[k] + gi[0][1] * q[k]) % p for k in range(m)]
        q2 = [(gi[1][0] * pp[k] + gi[1][1] * q[k]) % p for k in range(m)]
        T.append((a2, b2, p2, q2))
    # z, l, n rows (AF (18)) and the graph space
    Z, L, N = [], [], []
    for (a, b, pp, q) in T:
        aq, bq = tensor(a, q, p), tensor(b, q, p)
        ap, bp = tensor(a, pp, p), tensor(b, pp, p)
        Z.append(aq)
        L.append([(x - y) % p for x, y in zip(bq, ap)])
        N.append([(-x) % p for x in bp])
    dimG = F.rank([z + l + n for z, l, n in zip(Z, L, N)])
    dimV = F.rank(Z)
    out["r"], out["m"], out["dimG"], out["dimV"] = r, m, dimG, dimV
    Om = [i for i, (a, b, _, _) in enumerate(T) if any(cross(a, b, p))]
    Y = [i for i in range(r) if i not in Om]
    out["Omega"], out["Y"] = len(Om), len(Y)
    # point blocks
    def normalise(a):
        fa = sum(x * y for x, y in zip(f, a)) % p
        assert fa, "normalising functional vanishes on an a-point; change seed"
        iv = F.inv(fa)
        return tuple(x * iv % p for x in a)
    pts = {}
    for i in Y:
        pts.setdefault(normalise(T[i][0]), []).append(i)
    P = sorted(pts)
    blocks = []      # (point, basis of X_P)
    for pt in P:
        R, _ = F.rref([Z[i] for i in pts[pt]])
        blocks.append((pt, R))
    dims = [len(R) for _, R in blocks]
    allbasis = [v for _, R in blocks for v in R]
    out["nY_points"] = len(P)
    out["block_dims"] = sorted(dims, reverse=True)
    out["sum_dP"] = sum(dims)
    out["direct"] = (F.rank(allbasis) == sum(dims) == dimV)
    out["fibre_sizes_are_2dP"] = all(len(pts[pt]) == 2 * len(R) for pt, R in blocks)
    # Is the pencil M(s,t) = s^2 + st T + t^2 N scalar on a block, i.e. is there one
    # pair (tau, nu) with l_t = tau z_t and n_t = nu z_t for all Y terms t of the block?
    scalar_blocks = 0
    for pt in P:
        quad = set()
        for i in pts[pt]:
            k = next(k for k in range(3 * m) if Z[i][k])
            iv = F.inv(Z[i][k])
            tl, tn = L[i][k] * iv % p, N[i][k] * iv % p
            if any((L[i][j] - tl * Z[i][j]) % p or (N[i][j] - tn * Z[i][j]) % p for j in range(3 * m)):
                quad.add(None)
            else:
                quad.add((tl, tn))
        if len(quad) == 1 and None not in quad:
            scalar_blocks += 1
    out["blocks_with_scalar_pencil"] = "%d of %d" % (scalar_blocks, len(P))
    # B = (pi_f, pi_f T, pi_f N) evaluated on a spanning set: use the terms.
    def pif(v):
        return [sum(f[i] * v[i * m + k] for i in range(3)) % p for k in range(m)]
    Brows = [pif(z) + pif(l) + pif(n) for z, l, n in zip(Z, L, N)]
    rankB = F.rank(Brows)
    out["rank_B"] = rankB
    out["dim_D"] = dimG - rankB
    pairs = [T[i][3] + T[i][2] for i in Om]
    out["u_Omega"] = F.rank(pairs)
    out["V_inf_dim"] = dimV - F.rank([pif(z) for z in Z])
    # defect vector(s) as combinations of the block basis, in terms of the Y terms
    # Work with Y terms as spanning set of G: rows (z,l,n); defect = combos c with
    # sum c_t Brow_t = 0 modulo combos with sum c_t (z,l,n)_t = 0.
    Yrows = [Z[i] + L[i] + N[i] for i in Y]
    kerB = F.left_kernel([Brows[i] for i in Y])
    Dvecs = []
    for c in kerB:
        v = [sum(ci * x for ci, x in zip(c, col)) % p for col in zip(*Yrows)]
        if any(v):
            Dvecs.append(v)
    Dbasis, _ = F.rref(Dvecs) if Dvecs else ([], [])
    assert len(Dbasis) == out["dim_D"], (len(Dbasis), out["dim_D"])
    # block coordinates of an element of V (static part), via the direct sum
    def blockparts(v):
        c = F.solve_in_span(allbasis, v)
        assert c is not None
        parts, k = [], 0
        for (pt, R) in blocks:
            cc = c[k:k + len(R)]
            k += len(R)
            parts.append([sum(ci * x for ci, x in zip(cc, col)) % p for col in zip(*R)] if any(cc) else None)
        return parts
    suppD = []
    for dv in Dbasis:
        parts = blockparts(dv[:3 * m])
        suppD.append([j for j, x in enumerate(parts) if x is not None])
    out["supp_D"] = [len(s) for s in suppD]
    # collinearity/rank of the defect support
    out["supp_D_point_rank"] = [F.rank([list(P[j]) for j in s]) for s in suppD]
    # incidence of the Omega places
    places = []
    for i in Om:
        a, b, _, _ = T[i]
        n = cross(a, b, p)
        parts = blockparts(Z[i])
        supp = [j for j, x in enumerate(parts) if x is not None]
        on = [j for j in supp if sum(x * y for x, y in zip(n, P[j])) % p == 0]
        off = [j for j in supp if j not in on]
        places.append((len(supp), len(on), len(off)))
    out["places(support,on_line,off_line)"] = places
    out["nonincident_places"] = sum(1 for s in places if s[2] > 0)
    # Z7 in the form of Satz 6: for c in the kernel of the Omega pairs and every block P,
    # sum_w c_w sigma_w(P) z_{w,P} and sum_w c_w tau_w(P) z_{w,P} lie in the P-component of D,
    # where P = sigma a_w + tau b_w on the raw line (tested here for places lying on their lines).
    Rpair = F.left_kernel(pairs)
    allparts = {i: blockparts(Z[i]) for i in Om}
    z7_ok = True
    for c in Rpair:
        for j, pt in enumerate(P):
            acc_s, acc_t = [0] * (3 * m), [0] * (3 * m)
            for cw, i in zip(c, Om):
                zp = allparts[i][j]
                if zp is None or not cw:
                    continue
                a_, b_, _, _ = T[i]
                st = F.solve_in_span([a_, b_], list(pt))
                if st is None:        # off-line component: only possible on the defect support
                    z7_ok = z7_ok and any(j in sd for sd in suppD)
                    continue
                acc_s = [(x + cw * st[0] * y) % p for x, y in zip(acc_s, zp)]
                acc_t = [(x + cw * st[1] * y) % p for x, y in zip(acc_t, zp)]
            if any(acc_s) or any(acc_t):
                z7_ok = z7_ok and any(j in sd for sd in suppD)
    out["dim_R_pair"] = len(Rpair)
    out["Z7_outside_defect_support"] = z7_ok
    # ranks of the right factors on Y
    out["Y_rank_mu"] = sorted(F.rank([T[i][2], T[i][3]]) for i in Y)
    out["Y_rank_mu_hist"] = {k: out["Y_rank_mu"].count(k) for k in set(out["Y_rank_mu"])}
    del out["Y_rank_mu"]
    # distinct roots (b = beta a on Y) and class sizes
    roots = {}
    for i in Y:
        a, b, _, _ = T[i]
        k = next(k for k in range(3) if a[k])
        beta = b[k] * F.inv(a[k]) % p
        assert all((b[j] - beta * a[j]) % p == 0 for j in range(3))
        roots.setdefault(beta, []).append(i)
    out["root_class_sizes"] = sorted((len(v) for v in roots.values()), reverse=True)
    # delta_beta = corank of pi_f M_beta
    deltas = {}
    for beta in roots:
        rows = [[(beta * beta * x - beta * y + z) % p for x, y, z in zip(pif(Z[i]), pif(L[i]), pif(N[i]))] for i in range(r)]
        deltas[beta] = m - F.rank(rows)
    out["delta_by_class(m_beta,delta)"] = sorted(((len(roots[b]), deltas[b]) for b in roots), reverse=True)
    out["sum_delta"] = sum(deltas.values())
    if verbose:
        print(fn, "ring", ring, "mod", p, "seed", seed)
        for k, v in out.items():
            print("  ", k, "=", v)
    return out


if __name__ == "__main__":
    fn = sys.argv[1]
    p = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] != "-" else None
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    analyse(fn, p, seed)
