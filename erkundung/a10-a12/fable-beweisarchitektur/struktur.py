"""Structure checks for the report (sections 3 to 6).

Part A: substitution bounds on arbitrary binary algorithms (lemma S).
Part B: tight algorithms (|Omega| = m + 1 at r = 5m - 1): local spaces
        W_{P,c}, relations Lambda, sparsity, the maps Y of H0.
Part C: two small Fano facts (zero-sum sets are affine, rainbow lines).
Only input factors are read.  Python 3.10+, standard library.
"""
import random
import sys
from itertools import product

from gf2 import rank, tensor, echelon, reduce
from binaer_woerterbuch import load, blocks, colour_values

POINTS = range(1, 8)


def par(x):
    return bin(x).count("1") & 1


def on_line(n, p):
    return par(n & p) == 0


def kernel(vectors):
    """Kernel of e_i -> vectors[i]; returned as bit masks over the indices."""
    basis, out = {}, []
    for i, v in enumerate(vectors):
        mask = 1 << i
        while v:
            h = v.bit_length()
            if h not in basis:
                basis[h] = (v, mask)
                break
            w, wm = basis[h]
            v ^= w
            mask ^= wm
        if not v:
            out.append(mask)
    return out


def inter(a, b):
    return rank(a) + rank(b) - rank(list(a) + list(b))


def paths(m, terms):
    width = 3 * m
    out = []
    for cols, rows in terms:
        left, right = colour_values(cols, rows)
        out.append(sum(tensor(left[c], right[c], m) << (c * width) for c in range(3)))
    return out


def sub_dim(V, m, gens):
    """dim of V cap (span gens)^3, gens a list of vectors of E = F2^3 (x) F2^m."""
    width = 3 * m
    box = [g << (c * width) for g in gens for c in range(3)]
    return rank(V) + rank(box) - rank(V + box)


def formula_s(label, m, terms, trials=40):
    """Lemma S as an equality: rank of the products modulo U' equals
    r - 3j - dim(V cap (F2^3 (x) U')^3), for random subspaces U' of X."""
    rng = random.Random(1)
    r = len(terms)
    V = list(echelon(paths(m, terms)).values())
    ok = True
    for _ in range(trials):
        j = rng.randint(1, min(m, 6))
        basis = {}
        while len(basis) < j:
            basis = echelon(list(basis.values()) + [rng.randrange(1, 1 << m)])

        def modulo(x):
            out = 0
            while x:
                h = x.bit_length()
                if h in basis:
                    x ^= basis[h]
                else:
                    out |= 1 << (h - 1)
                    x ^= 1 << (h - 1)
            return out

        prods = []
        for cols, rows in terms:
            rr = [modulo(x) for x in rows]
            prods.append(sum(tensor(cols[i], rr[k], m) << ((2 * i + k) * 3 * m)
                             for i in range(2) for k in range(2)))
        gens = [tensor(p, u, m) for p in (1, 2, 4) for u in basis.values()]
        ok &= rank(prods) == r - 3 * j - sub_dim(V, m, gens)
    print(f"A {label}: dimension formula of lemma S on {trials} random subspaces: {ok}")
    return ok


def part_a(label, m, terms, lower):
    """lower[k] = known lower bound for the rank of <3,2,k> over F2."""
    r = len(terms)
    V = list(echelon(paths(m, terms)).values())
    unit = [1 << j for j in range(m)]
    worst_u = max(sub_dim(V, m, [tensor(p, u, m) for p in (1, 2, 4)])
                  for u in range(1, 1 << m))
    worst_p = max(sub_dim(V, m, [tensor(p, x, m) for x in unit]) for p in POINTS)
    worst_l = max(sub_dim(V, m, [tensor(p, x, m) for x in unit for p in POINTS
                                 if on_line(n, p)]) for n in POINTS)
    bu = r - 3 - lower[m - 1]
    bp = r - m - (7 * m + 1) // 2
    bl = r - 2 * m - 2 * m
    ok = worst_u <= bu and worst_p <= bp and worst_l <= bl
    print(f"A {label}: m={m} r={r}  one column {worst_u}<={bu}  "
          f"one point {worst_p}<={bp}  one line {worst_l}<={bl}  ok={ok}")
    return ok


def part_b(label, m, terms):
    W, omega = {}, []
    for cols, rows in terms:
        left, right = colour_values(cols, rows)
        for c in range(3):
            if left[c]:
                W.setdefault((left[c], c), []).append(right[c])
        if all(left):
            omega.append((left, right))
    keys = sorted(W)
    dims = {k: rank(v) for k, v in W.items()}
    dim_v0 = rank([tensor(p, w, m) for (p, c), ws in W.items() for w in ws])
    direct = sum(dims.values()) == dim_v0 == 2 * m - 1
    disjoint = all(inter(W[a], W[b]) == 0 for i, a in enumerate(keys) for b in keys[i+1:])
    wp = {p: sum(dims.get((p, c), 0) for c in range(3)) for p in POINTS}
    pts = max(wp.values()) <= m // 2 - 1
    lsum = [sum(wp[p] for p in POINTS if on_line(n, p)) for n in POINTS]
    lines_ok = max(lsum) <= m - 1
    print(f"B {label}: m={m} Omega={len(omega)} sum dim W_Pc={sum(dims.values())} "
          f"dim V0={dim_v0} direct={direct} pairwise disjoint={disjoint}")
    print(f"    dims by point {[[dims.get((p, c), 0) for c in range(3)] for p in POINTS]}")
    print(f"    point sums max {max(wp.values())} <= {m//2-1}: {pts};  "
          f"line sums {lsum} <= {m-1}: {lines_ok}")
    # Relations Lambda: kernel of Omega -> direct sum of the W_{P,c}.
    cols = [sum(right[c] << (keys.index((left[c], c)) * m) for c in range(3))
            for left, right in omega]
    lam = kernel(cols)
    ok = direct and disjoint and pts and lines_ok and len(lam) >= 2
    for bitsel in range(1, 1 << len(lam)):
        t = 0
        for i, v in enumerate(lam):
            if bitsel >> i & 1:
                t ^= v
        sel = [omega[i] for i in range(len(omega)) if t >> i & 1]
        hit = {n for left, _ in sel for n in POINTS if all(on_line(n, p) for p in left)}
        groups = {}
        for left, right in sel:
            for c in range(3):
                groups.setdefault((left[c], c), []).append(right[c])
        small = min(len(g) for g in groups.values())
        ut = [x for _, right in sel for x in right[:2]]
        j = rank(ut)
        load_ = sum(inter(ws, ut) for ws in W.values())
        good = len(hit) >= 6 and small >= 2 and load_ <= 2 * j - 1
        ok &= good
        print(f"    relation |T|={len(sel)} lines hit={len(hit)} smallest group={small} "
              f"dim U_T={j} sum dim(W_Pc cap U_T)={load_} (bound {2*j-1}) ok={good}")
    # Astra's local count S.
    s = 0
    for p, c in keys:
        s += rank([sum((v >> i & 1) << k for k, v in enumerate(lam))
                   for i, (left, _) in enumerate(omega) if left[c] == p])
    print(f"    dim Lambda={len(lam)}  S={s}  (14 <= S <= m+4={m+4}: {14 <= s <= m+4})")
    ok &= 14 <= s <= m + 4
    # H0 = { Y : X -> F2^3 linear with Y(W_P) inside <P> }.
    eqs = []
    for p in POINTS:
        fs = [f for f in POINTS if on_line(f, p)][:2]
        for w in echelon([x for c in range(3) for x in W.get((p, c), [])]).values():
            for f in fs:
                eqs.append(sum(w << (i * m) for i in range(3) if f >> i & 1))
    # Unknown Y as 3m bits; solve eqs . Y = 0 through the transposed system.
    cols_y = [sum((e >> k & 1) << i for i, e in enumerate(eqs)) for k in range(3 * m)]
    h0 = kernel(cols_y)
    mask = (1 << m) - 1
    rows_y = [(y >> (i * m)) & mask for y in h0 for i in range(3)]

    def apply(y, w):
        return sum(par(((y >> (i * m)) & mask) & w) << i for i in range(3))

    ny = []
    for left, right in omega:
        yt = sum((apply(y, right[0]) != 0) << k for k, y in enumerate(h0))
        nrm = next(n for n in POINTS if all(on_line(n, p) for p in left))
        ny.append(tensor(nrm, yt, len(h0)))
    sym = []
    for (p, c), ws in W.items():
        for w in ws:
            sym.append(sum(tensor(p, apply(y, w), 3) << (9 * k) for k, y in enumerate(h0)))
    n = len(h0)
    print(f"    dim H0={n}  rank of rows={rank(rows_y)} (3n={3*n})  "
          f"rank N(x)y={rank(ny)} (3n)  L={rank(sym)} (6n={6*n})")
    ok &= rank(rows_y) == 3 * n == rank(ny) and rank(sym) == 6 * n
    return ok


def part_c():
    zero_sum = [s for s in range(1 << 7)
                if not any(par(sum(1 << k for k, p in enumerate(POINTS)
                                   if s >> k & 1 and p >> i & 1)) for i in range(3))]
    affine = {sum(1 << k for k, p in enumerate(POINTS) if par(a & p) ^ b)
              for a in range(8) for b in range(2)}
    ok = len(zero_sum) == 16 and set(zero_sum) == affine
    print(f"C zero-sum point sets: {len(zero_sum)}, all affine: {ok}")
    best = 0
    for col in product(range(3), repeat=7):
        rainbow = sum(1 for n in POINTS
                      if {col[p - 1] for p in POINTS if on_line(n, p)} == {0, 1, 2})
        best = max(best, rainbow)
    print(f"C maximal number of rainbow lines of a 3-colouring: {best}")
    return ok and best == 4


def main():
    good = True
    lower = {k: 5 * k for k in range(3, 10)}          # exact values for 3 <= k <= 9
    for name in ("verfahren/3x2x5-r25-hk71.json", "verfahren/3x2x6-r30-hk71.json",
                 "verfahren/3x2x7-r35-hk71.json", "verfahren/3x2x8-r40-hk71.json"):
        m, terms = load(name)
        good &= part_a(name.split("/")[-1], m, terms, lower)
        good &= formula_s(name.split("/")[-1], m, terms)
        if m == 5:
            good &= part_a("  two blocks of m=5", *blocks(m, terms, 2), lower)
    base = "erkundung/katalog-export/bausteine/"
    for name in ("3x2x16-r79-gf2-binaryTerms16.json", "3x2x17-r84-gf2-terms17.json",
                 "3x2x18-r89-gf2-binaryTerms18.json"):
        m, terms = load(base + name)
        good &= formula_s(name, m, terms)
        good &= part_b(name, m, terms)
    good &= part_c()
    print("all checks passed" if good else "CHECK FAILED")
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
