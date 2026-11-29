#!/usr/bin/env python3
"""S7-08, computation 3: the linear-algebra identities behind (KS'), Theta and (R2),
checked on synthetic data over GF(p).  This is NOT an algorithm for <3,2,12>;
it only tests statements that hold for arbitrary diagonal actions a_1, a_2 on
K^r and an arbitrary subspace J (the setting of K-21 (c), (d)).

For random points xi(t) (with repeated points, so fibres have several indices),
r = 58, a subspace J built as V*P_2 + (extra vectors) with dim V = 4:
  f0N  := {j in J : a_1 j, a_2 j in J}                       (K-21 (c))
  S    := {j in f0N : a_1 j, a_2 j in f0N}                    (K-21 (d))
  W2   := {v : v*P_2 inside J}                                (S7-01, 2.1)
  delta(h01,h02,h12) := (a1 h01 + a2 h02, -h01 + a2 h12, -h02 - a1 h12)
Checks:
  (i)   W2 = S
  (ii)  delta(f0N^3) lies in J30 := {(j0,j1,j2) in J^3 : j0 + a1 j1 + a2 j2 = 0}
  (iii) dim ker(delta on f0N^3) = dim S, so dim delta(f0N^3) = 3 dim f0N - dim S
  (iv)  for random b_0, b_1, b_2 and h in f0N^3:
        Theta(delta h) = -c1 h01 - c2 h02 - omega12 h12,  c_i = b_i - a_i b_0,
        omega12 = a1 b2 - a2 b1 = a1 c2 - a2 c1
  (v)   reported only: dim f0N, dim S*P_1 and whether f0N = S*P_1
The synthetic J is far from the residual case (dim J about 25, not 12); only
the identities (i)-(iv), which hold for any J, are tested.
Usage: python3 identitaeten.py [trials] [seed]
"""
import random
import sys

P = 1000003
R = 58


def rref(vecs):
    rows, piv = [], []
    for v in vecs:
        v = [x % P for x in v]
        for (c, rw) in zip(piv, rows):
            if v[c]:
                f = v[c]
                v = [(x - f * y) % P for x, y in zip(v, rw)]
        c = next((i for i, x in enumerate(v) if x), None)
        if c is None:
            continue
        inv = pow(v[c], P - 2, P)
        v = [x * inv % P for x in v]
        for i, rw in enumerate(rows):
            if rw[c]:
                f = rw[c]
                rows[i] = [(x - f * y) % P for x, y in zip(rw, v)]
        rows.append(v)
        piv.append(c)
    return rows, piv


def dim(vecs):
    return len(rref(vecs)[0])


def kernel(mat_cols, n):
    """kernel of the linear map given by column vectors mat_cols (list of n vectors)."""
    m = len(mat_cols[0])
    A = [[mat_cols[j][i] for j in range(n)] for i in range(m)]
    rows, piv = rref(A)
    free = [j for j in range(n) if j not in piv]
    ker = []
    for f in free:
        x = [0] * n
        x[f] = 1
        for rw, c in zip(rows, piv):
            x[c] = (-rw[f]) % P
        ker.append(x)
    return ker


def mul(a, v):
    return [x * y % P for x, y in zip(a, v)]


def add(*vs):
    return [sum(t) % P for t in zip(*vs)]


def scal(s, v):
    return [s * x % P for x in v]


def preimage_in(basis, maps, target):
    """basis of {x in span(basis): f(x) in span(target) for f in maps}."""
    trows, tpiv = rref(target)

    def reduce(v):
        v = [x % P for x in v]
        for c, rw in zip(tpiv, trows):
            if v[c]:
                f = v[c]
                v = [(x - f * y) % P for x, y in zip(v, rw)]
        return v
    cols = []
    for b in basis:
        img = []
        for f in maps:
            img += reduce(f(b))
        cols.append(img)
    ker = kernel(cols, len(basis))
    return [add(*[scal(c, b) for c, b in zip(k, basis)]) for k in ker]


def vP(V, a1, a2, d):
    out = list(V)
    cur = list(V)
    for _ in range(d):
        cur = [mul(a1, v) for v in cur] + [mul(a2, v) for v in cur]
        out += cur
    return rref(out)[0]


def trial(rnd):
    npts = rnd.randint(20, 40)
    pts = [(rnd.randrange(P), rnd.randrange(P)) for _ in range(npts)]
    xi = [pts[rnd.randrange(npts)] for _ in range(R)]
    a1 = [p[0] for p in xi]
    a2 = [p[1] for p in xi]
    V = [[rnd.randrange(P) for _ in range(R)] for _ in range(4)]
    extra = rnd.randint(0, 4)
    J = rref(vP(V, a1, a2, 2) + [[rnd.randrange(P) for _ in range(R)] for _ in range(extra)])[0]
    A = [lambda x: mul(a1, x), lambda x: mul(a2, x)]
    f0N = rref(preimage_in(J, A, J))[0]
    S = rref(preimage_in(f0N, A, f0N))[0]
    # W2 = {v in K^R : v, a_i v, a_i a_k v in J}
    E = [[1 if i == j else 0 for i in range(R)] for j in range(R)]
    P2maps = [lambda x: x, lambda x: mul(a1, x), lambda x: mul(a2, x),
              lambda x: mul(a1, mul(a1, x)), lambda x: mul(a1, mul(a2, x)), lambda x: mul(a2, mul(a2, x))]
    W2 = rref(preimage_in(E, P2maps, J))[0]
    ok_i = (len(W2) == len(S) and dim(W2 + S) == len(S))
    # delta on f0N^3
    n = len(f0N)
    zero = [0] * R
    cols = []
    for slot in range(3):
        for h in f0N:
            h01, h02, h12 = [h if s == slot else zero for s in range(3)]
            j0 = add(mul(a1, h01), mul(a2, h02))
            j1 = add(scal(P - 1, h01), mul(a2, h12))
            j2 = add(scal(P - 1, h02), scal(P - 1, mul(a1, h12)))
            cols.append((j0, j1, j2))
    Jrows = J
    in_J = lambda v: dim(Jrows + [v]) == len(Jrows)
    ok_ii = all(in_J(j0) and in_J(j1) and in_J(j2) and
                not any(add(j0, mul(a1, j1), mul(a2, j2))) for (j0, j1, j2) in cols)
    flat = [j0 + j1 + j2 for (j0, j1, j2) in cols]
    ker = kernel(flat, 3 * n)
    ok_iii = (len(ker) == len(S))
    # Theta formula
    b = [[rnd.randrange(P) for _ in range(R)] for _ in range(3)]
    c1 = add(b[1], scal(P - 1, mul(a1, b[0])))
    c2 = add(b[2], scal(P - 1, mul(a2, b[0])))
    om12 = add(mul(a1, b[2]), scal(P - 1, mul(a2, b[1])))
    om12b = add(mul(a1, c2), scal(P - 1, mul(a2, c1)))
    ok_iv = (om12 == om12b)
    for _ in range(3):
        h = [add(*[scal(rnd.randrange(P), v) for v in f0N]) if f0N else zero for _ in range(3)]
        j0 = add(mul(a1, h[0]), mul(a2, h[1]))
        j1 = add(scal(P - 1, h[0]), mul(a2, h[2]))
        j2 = add(scal(P - 1, h[1]), scal(P - 1, mul(a1, h[2])))
        th = add(mul(b[0], j0), mul(b[1], j1), mul(b[2], j2))
        rhs = scal(P - 1, add(mul(c1, h[0]), mul(c2, h[1]), mul(om12, h[2])))
        ok_iv &= (th == rhs)
    SP1 = vP(S, a1, a2, 1) if S else []
    return dict(dimJ=len(J), dimf0N=n, dimS=len(S), dimW2=len(W2), dimSP1=len(SP1),
                f0N_eq_SP1=(len(SP1) == n and dim(SP1 + f0N) == n),
                ok=(ok_i, ok_ii, ok_iii, ok_iv))


def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 20261129
    rnd = random.Random(seed)
    allok = True
    print("dimJ dimf0N dimS dimW2 dimS*P1 f0N=S*P1  (i) W2=S, (ii) delta in J30, (iii) ker=dimS, (iv) Theta")
    for _ in range(trials):
        d = trial(rnd)
        allok &= all(d["ok"])
        print(f"{d['dimJ']:<4} {d['dimf0N']:<7} {d['dimS']:<4} {d['dimW2']:<5} {d['dimSP1']:<7} "
              f"{str(d['f0N_eq_SP1']):<9} {d['ok']}")
    print("all checks (i)-(iv) hold:", allok)


if __name__ == "__main__":
    main()
