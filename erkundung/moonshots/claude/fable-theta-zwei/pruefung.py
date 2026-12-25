"""Checks for fable-theta-zwei.md.  Standard library only.  Sections follow the report."""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from f2 import echelon, kernel, parity, rank, reduce, span_set
from grad import H, degrees, load
from modell import Model, pt

ROOT = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
FAILED = []


def check(name, cond):
    print(("  ok   " if cond else "  FEHLER ") + name)
    if not cond:
        FAILED.append(name)


def wedge2(a, b):
    """a ^ b for a, b in F_2^3, coordinates (12, 02, 01) as an int."""
    g = lambda v, i: (v >> i) & 1
    return ((g(a, 1) & g(b, 2)) ^ (g(a, 2) & g(b, 1))) | (((g(a, 0) & g(b, 2)) ^ (g(a, 2) & g(b, 0))) << 1) \
        | (((g(a, 0) & g(b, 1)) ^ (g(a, 1) & g(b, 0))) << 2)


# --------------------------------------------------------------------------- 1. normal form
def alignment_rows(n0, n1, p, q):
    """Linear equations on (x, y) in (A (x) N)^2: bit 3c+i of x, and W + 3c+i for y."""
    dN = n0 + 2 * n1
    W = 3 * dN
    comp = lambda off, c: [1 << (off + 3 * c + i) for i in range(3)]

    def w(l, a):
        l0, l1, l2 = l & 1, (l >> 1) & 1, (l >> 2) & 1
        return [(a[2] if l1 else 0) ^ (a[1] if l2 else 0), (a[2] if l0 else 0) ^ (a[0] if l2 else 0),
                (a[1] if l0 else 0) ^ (a[0] if l1 else 0)]

    add = lambda u, v: [a ^ b for a, b in zip(u, v)]
    rows = []
    for c in range(n0):
        rows += w(p, comp(0, c)) + w(q, comp(W, c)) + w(p ^ q, add(comp(0, c), comp(W, c)))
    for k in range(n1):
        xs, xt = comp(0, n0 + 2 * k), comp(0, n0 + 2 * k + 1)
        ys, yt = comp(W, n0 + 2 * k), comp(W, n0 + 2 * k + 1)
        mid = add(xt, ys)
        rows += w(p, xs) + w(q, yt) + add(w(p, mid), w(q, xs)) + add(w(p, yt), w(q, mid))
    return [r for r in rows if r], W


def section1():
    print("1. Normalform (Satz G2): Parameterfamilie = Loesungsraum der Ausrichtungsgleichungen")
    for (n0, n1) in ((0, 1), (1, 1), (3, 1), (2, 2), (0, 4)):
        good = True
        bad_seen = False
        M = Model(n0, n1)
        Mbad = Model(n0, n1, twist=False)
        fam = {(p, q): g for p, q, g in M.families}
        fambad = {(p, q): g for p, q, g in Mbad.families}
        for p in range(8):
            for q in range(8):
                if p == 0 and q == 0:
                    continue
                rows, W = alignment_rows(n0, n1, p, q)
                sol = kernel(rows, 2 * W)
                vec = lambda g: g[0] | (g[1] << W)
                gens = [vec(g) for g in fam[(p, q)]]
                inside = all(all(parity(r & v) == 0 for r in rows) for v in gens)
                good &= inside and rank(gens) == len(sol)
                bad_seen |= any(parity(r & vec(g)) for g in fambad[(p, q)] for r in rows)
        check("Typ (%d,%d): alle 63 Lagen (p,q), Familie gleich Loesungsraum" % (n0, n1), good)
        check("Typ (%d,%d): Gegenprobe mit vertauschtem Keilanteil wird erkannt" % (n0, n1), bad_seen)


# --------------------------------------------------------------------------- 2. wedge point
def section2():
    print("2. Keilpunkt (Lemma S1): zulaessige Keilvektoren")
    ok = True
    for a0 in range(1, 8):
        plane = {wedge2(a0, b) for b in range(8)}
        for p in range(1, 8):
            for q in range(1, 8):
                if p == q:
                    continue
                allowed = {n for n in range(8) if wedge2(p, n) in plane and wedge2(q, n) in plane}
                expect = span_set([p, q]) if a0 in (p, q, p ^ q) else {0, a0}
                ok &= allowed == expect
            allowed = {n for n in range(8) if wedge2(p, n) in plane}
            ok &= allowed == (set(range(8)) if p == a0 else span_set([p, a0]))
    check("alle a0, alle Lagen: n in <a0> bzw. <p,q>, m in <P,a0> bzw. A", ok)


# --------------------------------------------------------------------------- 3. maximal model
def section3():
    print("3. Maximalmodell")
    for (n0, n1) in ((3, 0), (3, 1), (2, 2), (1, 3), (0, 4)):
        M = Model(n0, n1)
        d = len(M.rmax([]))
        check("Typ (%d,%d): dim R_max(A(x)N) = %d = 24h + 3(n0+4n1)" % (n0, n1, d),
              d == 24 * M.dN + 3 * (n0 + 4 * n1) and len(M.uinf([])) == M.W)
    M0 = Model(3, 1, with_y=False)
    check("Gegenprobe: ohne Y-Produkte ist A(x)N nicht selbstvertraeglich (dim U_inf = %d < 15)" % len(M0.uinf([])),
          len(M0.uinf([])) < 15)

    for label, M in (("Maximalmodell", Model(3, 1)), ("verfeinert, a0 = 1", Model(3, 1, a0=1))):
        stats = {}
        rdims = {}
        good = []
        for e in range(1, 1 << M.W):
            du = len(M.uinf([e]))
            inv = M.eta_invariants(e)
            j0 = int(any((e >> (3 * c)) & 1 for c in (3, 4)))  # eta restricted to a0 (x) <s,t>, a0 = first basis vector
            key = (inv, j0, du)
            stats[key] = stats.get(key, 0) + 1
            if du == 14:
                good.append(e)
                rdims[M.last_rmax_dim] = rdims.get(M.last_rmax_dim, 0) + 1
        print("  Typ (3,1), %s: alle 32767 Hyperebenen; (Rang eta, Rang N0-Teil, Rang N1-Teil), eta(a0(x)J*)!=0, dim U_inf: Anzahl"
              % label)
        for key in sorted(stats):
            print("    ", key, stats[key])
        print("    selbstvertraeglich:", len(good), " dim R_max(U_eta) -> Anzahl:", sorted(rdims.items()))
        if label != "Maximalmodell":
            check("verfeinert: alle 24576 Hyperebenen mit eta(a0(x)J*) != 0 sind selbstvertraeglich, insgesamt 31296",
                  all(k[2] == 14 for k in stats if k[1] == 1) and sum(v for k, v in stats.items() if k[1] == 1) == 24576
                  and len(good) == 31296)
        if label == "Maximalmodell":
            check("Maximalmodell: U_eta selbstvertraeglich genau dann, wenn der N1-Teil von eta nicht null ist",
                  all((k[0][2] >= 1) == (k[2] == 14) for k in stats) and len(good) == 32256)
        sample = good[:: max(1, len(good) // 12)][:12]
        degs = set()
        for e in sample:
            m, pr = M.in_coordinates([e])
            degs.add(tuple(degrees(m, pr)[0]))
        check("%s: H_v des Modells hat genau drei Erzeuger vom Grad 0 und einen vom Grad 1 (%d Hyperebenen)"
              % (label, len(sample)), degs == {(3, 1, 0)})

    rng = random.Random(20261225)
    for (n0, n1, a0, cods, trials) in ((3, 1, None, (2, 3), 150), (3, 1, 1, (2, 3), 150),
                                       (2, 2, None, (4, 5, 6), 40), (2, 2, 1, (4, 5, 6), 40)):
        M = Model(n0, n1, a0=a0)
        for cod in cods:
            stats = {}
            degs = set()
            done = 0
            while done < trials:
                etas = [rng.randrange(1, 1 << M.W) for _ in range(cod)]
                if rank(etas) < cod:
                    continue
                done += 1
                du = len(M.uinf(etas))
                stats[du] = stats.get(du, 0) + 1
                if du == M.W - cod and len(degs) < 2:
                    m, pr = M.in_coordinates(etas)
                    degs.add(tuple(degrees(m, pr)[0]))
            print("  Stichprobe Typ (%d,%d)%s, dim U = %d: dim U_inf -> Anzahl %s; Grade %s"
                  % (n0, n1, "" if a0 is None else ", verfeinert", M.W - cod, sorted(stats.items()), sorted(degs)))


# --------------------------------------------------------------------------- 4. witness and catalogue
def coordinate_maps(m, prods):
    """Binary aligned maps, generators of degree one and the list of coordinate maps (N0, then (k,s), (k,t))."""
    mask = (1 << (3 * m)) - 1
    H0, H1 = H(m, prods, 0), H(m, prods, 1)
    piv = echelon(list(H0) + [v << (3 * m) for v in H0])
    gens = []
    for v in H1:
        r = reduce(piv, v)
        if r:
            piv[r.bit_length() - 1] = r
            gens.append(v)
    maps = list(H0)
    for v in gens:
        maps += [v & mask, v >> (3 * m)]
    return len(H0), len(gens), maps


def section4():
    print("4. Vorhandene Verfahren")
    files = [("erkundung/moonshots/claude/opus-vh-ersparnis-eins/zeuge-verdreht.json", True),
             ("erkundung/steigung-fuenf/pappus/3x2x17-r84-gf2.json", False),
             ("erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json", False),
             ("verfahren/3x2x7-r35-hk71.json", False)]
    for rel, twisted in files:
        m, prods = load(os.path.join(ROOT, rel))
        degs, h = degrees(m, prods, 2)
        n0, n1, maps = coordinate_maps(m, prods)
        dN = n0 + 2 * n1
        W = 3 * dN
        name = os.path.basename(rel)
        print("  %s: m = %d, r = %d, Grade %s, n0 = %d, n1 = %d" % (name, m, len(prods), degs, n0, n1))

        def E(rho):
            c = 0
            for k, Mp in enumerate(maps):
                for i in range(3):
                    if parity(((Mp >> (i * m)) & ((1 << m) - 1)) & rho):
                        c |= 1 << (3 * k + i)
            return c

        def AE(l, w):
            v = 0
            for i in range(3):
                if (l >> i) & 1:
                    v |= w << (i * W)
            return v

        def kappa(v):
            out = 0
            for c in range(dN):
                g = lambda i, j: (v >> (i * W + 3 * c + j)) & 1
                for idx, (i, j) in enumerate(((1, 2), (0, 2), (0, 1))):
                    if g(i, j) ^ g(j, i):
                        out |= 1 << (3 * c + idx)
            return out

        U = [E(1 << j) for j in range(m)]
        check("%s: Grade <= 1 erschoepfen H_v (kein Erzeuger vom Grad 2)" % name, degs[2] == 0 and rank(maps) == dN)
        check("%s: U = A (x) N, dim U = %d = 3 dim N" % (name, rank(U)), rank(U) == 3 * dN)
        AU = [kappa(AE(a, u)) for a in (1, 2, 4) for u in U]
        # Z(U): zeta in Hom(N, A) with (id (x) zeta)(u) symmetric; unknown bit 3c+i = coefficient a_i of zeta(n_c)
        rows = []
        for u in U:
            for (i, j) in ((1, 2), (0, 2), (0, 1)):
                r = 0
                for c in range(dN):
                    if (u >> (3 * c + i)) & 1:
                        r ^= 1 << (3 * c + j)
                    if (u >> (3 * c + j)) & 1:
                        r ^= 1 << (3 * c + i)
                rows.append(r)
        check("%s: dim A^U = 3h - dim Z(U) (= %d)" % (name, rank(AU)), rank(AU) == 3 * dN - len(kernel(rows, 3 * dN)))
        # normal form and normals on the real products
        M = Model(n0, n1)
        fam = {(p, q): g for p, q, g in M.families}
        normals = []
        solvable = True
        for p, q, x, y in prods:
            gens = fam[(p, q)]
            target = E(x) | (E(y) << W)
            vecs = [g[0] | (g[1] << W) for g in gens]
            # solve sum c_g vecs_g = target
            pv = {}
            for idx, v in enumerate(vecs):
                r, comb = v, 1 << idx
                while r:
                    hh = r.bit_length() - 1
                    if hh in pv:
                        r ^= pv[hh][0]
                        comb ^= pv[hh][1]
                    else:
                        pv[hh] = (r, comb)
                        break
            r, comb = target, 0
            while r:
                hh = r.bit_length() - 1
                if hh not in pv:
                    break
                r ^= pv[hh][0]
                comb ^= pv[hh][1]
            if r:
                solvable = False
                continue
            if p and q and p != q:
                nu = comb & ((1 << dN) - 1)
                w = wedge2(p, q)
                normals.append(sum(w << (3 * c) for c in range(dN) if (nu >> c) & 1))
        check("%s: jedes Produkt hat die Normalform" % name, solvable)
        check("%s: die Normalen der Omega spannen A^U" % name,
              rank(normals) == rank(AU) and rank(normals + AU) == rank(AU))
        comps = [(l, rho) for p, q, x, y in prods for (l, rho) in ((p, x), (q, y), (p ^ q, x ^ y)) if l and rho]
        calU = [AE(l, E(rho)) for l, rho in comps]
        kap = [kappa(v) for v in calU]
        coeff = {(v >> (3 * c)) & 7 for v in kap for c in range(dN)} - {0}
        cands = [a for a in range(1, 8) if coeff <= {wedge2(a, b) for b in range(8)}]
        print("    dim Summe der Farbhuellen = %d, Keilwerte: dim %d, Koeffizientenraum in L2A: dim %d, Keilpunkte %s"
              % (rank(calU), rank(kap), rank(list(coeff)), cands if coeff else "beliebig"))
        if twisted:
            check("%s: genau ein Keilpunkt" % name, len(cands) == 1)
            a0 = cands[0]
            T = [AE(l, a0 << (3 * c)) for l in (1, 2, 4) for c in range(n0, dN)]
            S = [AE(P, P << (3 * c)) for P in range(1, 8) for c in range(dN)]
            check("%s: Saettigung, Summe der Farbhuellen + T = S (x) N + T (dim %d)" % (name, rank(calU + T)),
                  rank(calU + T) == rank(S + T) == rank(calU + T + S))
            wrong = [b0 for b0 in range(1, 8) if b0 != a0]
            seen = all(rank(calU + [AE(l, b0 << (3 * c)) for l in (1, 2, 4) for c in range(n0, dN)])
                       != rank(S + [AE(l, b0 << (3 * c)) for l in (1, 2, 4) for c in range(n0, dN)]) for b0 in wrong)
            check("%s: Gegenprobe, mit jedem falschen Keilpunkt scheitert die Saettigung" % name, seen)


if __name__ == "__main__":
    section1()
    section2()
    section3()
    section4()
    print("Fehler:", len(FAILED))
    sys.exit(1 if FAILED else 0)
