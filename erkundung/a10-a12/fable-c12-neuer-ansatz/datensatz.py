"""Binary dictionary for non-tight algorithms of <3,2,m> over GF(2).

Notation as in the report (sections 1-3).  For every term t with left matrix
A_t (3x2) and right matrix B_t (2xm):
    l_c(t) = A_t v_c,  rho_c(t) = (J v_c)^T B_t   (three colours c),
    z(t) = (l_c (x) rho_c)_c  in E^3,   E = F2^3 (x) F2^m.
Y = terms of left rank one, Omega = terms of left rank two.

Checked on every algorithm (only input factors are read):
  (D1) u := dim V - rank z(Y) equals the dimension of the space U of
       functionals on V that vanish on z(Y); the signature of an Omega term is
       its class in V / V_Y.
  (D2) N is injective on Rel_Y (relations among the z(t), t in Y), so
       dim E_Y = |Y| - rank z(Y) for E_Y = N(Rel_Y); E_Y lies in
       E_Y+ = span of all l_c (x) rho_c' of Y terms.
  (D3) the class map  U^perp -> E / E_Y+,  x -> sum_t x_t [l_0 (x) rho_1],
       is onto with kernel of dimension dim E_Y+ - dim E_Y.
  (D4) if E_Y+ = E_Y: the classes of Omega_0 (signature zero) are independent
       modulo E_Y.
  (D5) if moreover V_Y is the product of its pure parts B_c: every Omega_0
       term has right rank two, and the group relations Lambda_0 among the
       Omega_0 terms are listed with their weights.
Non-tight test algorithms are produced from known ones by exchange moves that
keep the span of the products (see `exchange`).
"""
import json
import random
import sys
from pathlib import Path

from gf2 import rank, tensor, echelon


def reduce(v, basis):
    """Canonical remainder modulo the span of an echelon basis (linear in v).

    gf2.reduce stops at the first leading bit without pivot; its result is a
    representative of the coset, but not a canonical one.
    """
    for h in sorted(basis, reverse=True):
        if v >> (h - 1) & 1:
            v ^= basis[h]
    return v

ROOT = Path(__file__).resolve().parents[3]
TRIALS = 60


def bits(row):
    return sum((int(x) & 1) << i for i, x in enumerate(row))


def load(name):
    data = json.loads((ROOT / name).read_text())
    terms = []
    for prod in data.get("products") or data["summanden"]:
        cols = [bits(col) for col in zip(*prod["u"])]
        rows = [bits(row) for row in prod["v"]]
        terms.append((cols, rows))
    return data.get("m") or data["format"][2], terms


def blocks(m, terms, copies):
    out = []
    for k in range(copies):
        for cols, rows in terms:
            out.append((list(cols), [x << (k * m) for x in rows]))
    return m * copies, out


def colour_values(cols, rows):
    left = [cols[0], cols[1], cols[0] ^ cols[1]]
    right = [rows[1], rows[0], rows[0] ^ rows[1]]
    return left, right


def kernel(vectors):
    """Basis of {x : sum x_i vectors[i] = 0} as bit masks over the index."""
    basis, out = {}, []
    for i, v in enumerate(vectors):
        comb = 1 << i
        while v:
            h = v.bit_length()
            if h not in basis:
                basis[h] = (v, comb)
                break
            w, c = basis[h]
            v ^= w
            comb ^= c
        if not v:
            out.append(comb)
    return out


def valid(m, terms):
    width = 3 * m
    products, paths = [], []
    for cols, rows in terms:
        left, right = colour_values(cols, rows)
        z = 0
        for c in range(3):
            z |= tensor(left[c], right[c], m) << (c * width)
        paths.append(z)
        prod = 0
        for i in range(2):
            for j in range(2):
                prod |= tensor(cols[i], rows[j], m) << ((2 * i + j) * width)
        products.append(prod)
    rp = rank(products)
    return rp == len(terms) and rp - rank(paths) == 3 * m


def product_of(cols, rows, m):
    width = 3 * m
    prod = 0
    for i in range(2):
        for j in range(2):
            prod |= tensor(cols[i], rows[j], m) << ((2 * i + j) * width)
    return prod


def path_of(cols, rows, m):
    left, right = colour_values(cols, rows)
    z = 0
    for c in range(3):
        z |= tensor(left[c], right[c], m) << (c * 3 * m)
    return z


def exchange(m, terms, steps, rng):
    """Replace terms by other rank one tensors of the same product span.

    A pair (A, B) has its product in the span R of the products as soon as
    its path vector lies in V (the kernel of the path map on R is tau(E),
    which R contains).  Pick a left matrix A, solve the linear system for B,
    and swap the new product for an old term that occurs in its expansion.
    """
    terms = [(list(c), list(r)) for c, r in terms]
    done = 0
    for _ in range(steps * 40):
        if done >= steps:
            break
        V = echelon([path_of(c, r, m) for c, r in terms])
        cols = [rng.randrange(8), rng.randrange(8)]
        if cols == [0, 0]:
            continue
        # unknown B: basis vectors of the 2m right coordinates
        gens = []
        for k in range(2 * m):
            rows = [1 << k, 0] if k < m else [0, 1 << (k - m)]
            gens.append(reduce(path_of(cols, rows, m), V))
        sols = kernel(gens)
        if not sols:
            continue
        comb = 0
        for sol in sols:
            if rng.random() < 0.5:
                comb ^= sol
        if not comb:
            comb = rng.choice(sols)
        rows = [comb & ((1 << m) - 1), comb >> m]
        if rows == [0, 0]:
            continue
        new = product_of(cols, rows, m)
        prods = [product_of(c, r, m) for c, r in terms]
        if new in prods:
            continue
        dep = kernel(prods + [new])
        if len(dep) != 1:
            continue
        cand = [i for i in range(len(terms)) if dep[0] >> i & 1]
        if not cand:
            continue
        terms[rng.choice(cand)] = (cols, rows)
        done += 1
    return terms, done


def analyse(label, m, terms, verbose=True):
    r = len(terms)
    width = 3 * m
    info = []
    for cols, rows in terms:
        left, right = colour_values(cols, rows)
        vals = [tensor(left[c], right[c], m) for c in range(3)]
        z = vals[0] | vals[1] << width | vals[2] << 2 * width
        zero = [c for c in range(3) if left[c] == 0]
        info.append(dict(left=left, right=right, vals=vals, z=z,
                         y=bool(zero), cls=zero[0] if zero else None,
                         n01=tensor(left[0], right[1], m)))
    Y = [x for x in info if x["y"]]
    Om = [x for x in info if not x["y"]]
    dimV = rank([x["z"] for x in info])
    VY = echelon([x["z"] for x in Y])
    u = dimV - len(VY)
    l0 = 2 * len(VY) - len(Y)
    ok = True
    # signatures: Omega terms modulo V_Y
    sig = [reduce(x["z"], VY) for x in Om]
    ok &= rank(sig) == u                                    # (D1)
    om0 = [x for x, s in zip(Om, sig) if s == 0]
    # (D2)
    relY = kernel([x["z"] for x in Y])
    EY = []
    for comb in relY:
        n = 0
        for i, x in enumerate(Y):
            if comb >> i & 1:
                n ^= x["n01"]
        EY.append(n)
    dimEY = rank(EY)
    ok &= dimEY == len(relY) == len(Y) - len(VY)
    EYp = echelon([tensor(x["left"][c], x["right"][d], m)
                   for x in Y for c in range(3) for d in range(3)])
    ok &= all(reduce(n, EYp) == 0 for n in EY)
    defect = len(EYp) - dimEY
    # (D3) class map on U^perp
    uperp = kernel(sig)            # combinations of Omega terms landing in V_Y
    # kernel(sig) uses reduced vectors: combination lies in V_Y iff reduced sum = 0
    images = []
    for comb in uperp:
        n = 0
        for i, x in enumerate(Om):
            if comb >> i & 1:
                n ^= x["n01"]
        images.append(reduce(n, EYp))
    ok &= len(uperp) == len(Om) - u
    rk = rank(images)
    ok &= rk == 3 * m - len(EYp)
    ok &= len(uperp) - rk == defect
    # (D4)
    cls0 = rank([reduce(x["n01"], EYp) for x in om0])
    d4 = None
    if defect == 0:
        d4 = cls0 == len(om0)
        ok &= d4
    ok &= cls0 >= len(om0) - defect
    # pure parts of V_Y
    pure = []
    for c in range(3):
        mask = ((1 << width) - 1) << (c * width)
        # elements of V_Y supported in channel c
        gens = list(VY.values())
        ker = kernel([g & ~mask for g in gens])
        part = []
        for comb in ker:
            v = 0
            for i, g in enumerate(gens):
                if comb >> i & 1:
                    v ^= g
            part.append(v >> (c * width))
        pure.append(echelon(part))
    beta = [len(p) for p in pure]
    product = sum(beta) == len(VY)
    d5 = ""
    if product:
        # W_{P,c} and point directness
        direct = True
        for c in range(3):
            tot = 0
            for P in range(1, 8):
                # W_{P,c} = {w : P (x) w in B_c}: solve by linear algebra
                cand = [tensor(P, 1 << k, m) for k in range(m)]
                kk = kernel([reduce(x, pure[c]) for x in cand])
                tot += len(kk)
            direct &= tot == beta[c]
        rank2 = all(rank(x["right"][:2]) == 2 for x in om0)
        # group relations among Omega_0
        rows = []
        for x in om0:
            v = 0
            for c in range(3):
                v |= x["right"][c] << (m * (8 * c + x["left"][c]))
            rows.append(v)
        lam = kernel(rows)
        # weights of all nonzero relations (dimension is small)
        wts = []
        if len(lam) <= 12:
            for k in range(1, 1 << len(lam)):
                comb = 0
                for j in range(len(lam)):
                    if k >> j & 1:
                        comb ^= lam[j]
                wts.append(bin(comb).count("1"))
        xspan = rank([x["right"][c] for x in om0 for c in range(2)])
        d5 = (f" product=True pointdirect={direct} rank2_on_Om0={rank2} "
              f"dimLambda0={len(lam)} minweight={min(wts) if wts else '-'} "
              f"l={m - xspan if om0 else '-'}")
        ok &= rank2 if (r == 5 * m - 1 and defect == 0) else True
    if verbose:
        print(f"{label}: m={m} r={r} Omega={len(Om)} Y={len(Y)} dimV={dimV} "
              f"u={u} l0={l0} Omega0={len(om0)} dimEY={dimEY} "
              f"dimEY+={len(EYp)} classes0={cls0} beta={beta}{d5} "
              f"D1-D4={'ok' if ok else 'FAILED'}")
    return ok, dict(u=u, l0=l0, omega=len(Om), om0=len(om0), defect=defect,
                    product=product)


def main():
    good = True
    rng = random.Random(20261220)
    sources = []
    for name in ("verfahren/3x2x5-r25-hk71.json", "verfahren/3x2x6-r30-hk71.json",
                 "verfahren/3x2x7-r35-hk71.json", "verfahren/3x2x8-r40-hk71.json"):
        m, terms = load(name)
        sources.append((name.split("/")[-1], m, terms))
        if m in (5, 6):
            sources.append((f"two blocks m={2 * m}", *blocks(m, terms, 2)))
    base = "erkundung/katalog-export/bausteine/"
    for name in ("3x2x16-r79-gf2-binaryTerms16.json", "3x2x17-r84-gf2-terms17.json",
                 "3x2x18-r89-gf2-binaryTerms18.json"):
        m, terms = load(base + name)
        sources.append((name, m, terms))
    stats = {}
    for label, m, terms in sources:
        ok, _ = analyse(label, m, terms)
        good &= ok
        shown = 0
        for trial in range(TRIALS):
            steps = rng.choice((1, 2, 3, 5, 8, 12))
            new, done = exchange(m, terms, steps, rng)
            if not done:
                continue
            assert valid(m, new)
            ok, d = analyse(f"  {label} moved x{done}", m, new, verbose=False)
            good &= ok
            key = (label, d["omega"], d["u"], d["l0"], d["om0"], d["defect"], d["product"])
            if key not in stats:
                stats[key] = 0
                if shown < 4 and (d["u"] or d["defect"]):
                    analyse(f"  moved x{done}", m, new)
                    shown += 1
            stats[key] += 1
    print("summary (source, |Omega|, u, l0, |Omega0|, defect, product): count")
    for key in sorted(stats):
        print("  ", key, stats[key])
    print("all checks passed" if good else "CHECK FAILED")
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
