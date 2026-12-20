"""Astra's residual test (section 7) for <3,2,m> over F2, checked independently.

Product row of a term (alpha, beta): vec(alpha) (x) vec(beta), alpha 3x2, beta 2xm.
Path map: alpha=(a|b) columns, beta=(p;q) rows,
  (a,b) (x) (p,q)  ->  ( a(x)q , b(x)p , (a+b)(x)(p+q) ).
Claim: kernel of the path map on F^6 (x) F^{2m} is exactly the span of the 3m
targets E_{i0}(x)E_{0j} + E_{i1}(x)E_{1j}.  Hence a family of terms admits output
factors (Brent) iff rank(products) - rank(paths) = 3m.
Python 3.10+, standard library only.
"""
import json, sys, random
from fractions import Fraction
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def rank(rows):
    basis = {}
    for x in rows:
        while x:
            h = x.bit_length()
            if h in basis:
                x ^= basis[h]
            else:
                basis[h] = x
                break
    return len(basis)


def vec_bits(mat):
    return sum(v << (i * len(mat[0]) + j) for i, row in enumerate(mat) for j, v in enumerate(row) if v)


def prod_row(alpha, beta, m):
    a6, b2m = vec_bits(alpha), vec_bits(beta)
    return sum(b2m << (2 * m * i) for i in range(6) if a6 >> i & 1)


def outer(x, y, m):
    return sum(y << (m * i) for i in range(3) if x >> i & 1)


def path_row(alpha, beta, m):
    a = sum(alpha[i][0] << i for i in range(3))
    b = sum(alpha[i][1] << i for i in range(3))
    p = sum(beta[0][j] << j for j in range(m))
    q = sum(beta[1][j] << j for j in range(m))
    return outer(a, q, m) | outer(b, p, m) << (3 * m) | outer(a ^ b, p ^ q, m) << (6 * m)


def unit(r, c, i, j):
    return [[int((x, y) == (i, j)) for y in range(c)] for x in range(r)]


def kernel_check(m):
    # path map on all 6*2m elementary tensors; kernel dimension = 12m - rank
    imgs = [path_row(unit(3, 2, i, k), unit(2, m, l, j), m)
            for i, k, l, j in product(range(3), range(2), range(2), range(m))]
    # elementary tensor E_ik (x) E_lj has index (2i+k)*2m + (l*m+j); same order as above
    r = rank(imgs)
    targets = [prod_row(unit(3, 2, i, 0), unit(2, m, 0, j), m) ^ prod_row(unit(3, 2, i, 1), unit(2, m, 1, j), m)
               for i, j in product(range(3), range(m))]
    t_in_kernel = all(path_row_linear(t, imgs, m) == 0 for t in targets)
    return 12 * m - r, rank(targets), t_in_kernel


def path_row_linear(row, imgs, m):
    out = 0
    for idx in range(12 * m):
        if row >> idx & 1:
            out ^= imgs[idx]
    return out


def to_f2(x):
    f = Fraction(str(x))
    if f.denominator % 2 == 0:
        raise ValueError("non-integral at 2: " + str(x))
    return (f.numerator * pow(f.denominator, -1, 2)) % 2


def load(path):
    d = json.loads((ROOT / path).read_text())
    terms = d.get('products') or d.get('summanden')
    m = len(terms[0]['v'][0])
    out = [([[to_f2(x) for x in r] for r in t['u']], [[to_f2(x) for x in r] for r in t['v']],
            [[to_f2(x) for x in r] for r in t['w']]) for t in terms]
    return m, out


def brent_direct(m, terms):
    # independent check with the output factors: sum u (x) v (x) w = <3,2,m>
    errors = 0
    for i, k, l, j, i2, j2 in product(range(3), range(2), range(2), range(m), range(3), range(m)):
        s = sum(u[i][k] & v[l][j] & w[i2][j2] for u, v, w in terms) & 1
        t = int(k == l and i == i2 and j == j2)
        errors += s != t
    return errors


def test(m, terms):
    P = [prod_row(u, v, m) for u, v, _ in terms]
    Q = [path_row(u, v, m) for u, v, _ in terms]
    rp, rq = rank(P), rank(Q)
    return rp, rq, rp - rq == 3 * m


def outputs(m, terms):
    # sufficiency, constructively: write every target in the span of the product rows
    rows = [prod_row(u, v, m) for u, v, _ in terms]
    basis = {}
    for t, x in enumerate(rows):
        mask = 1 << t
        while x and x.bit_length() in basis:
            y, my = basis[x.bit_length()]
            x ^= y; mask ^= my
        if x:
            basis[x.bit_length()] = (x, mask)
    W = [[[0] * m for _ in range(3)] for _ in terms]
    for i, j in product(range(3), range(m)):
        x = prod_row(unit(3, 2, i, 0), unit(2, m, 0, j), m) ^ prod_row(unit(3, 2, i, 1), unit(2, m, 1, j), m)
        mask = 0
        while x and x.bit_length() in basis:
            y, my = basis[x.bit_length()]
            x ^= y; mask ^= my
        if x:
            return None
        for t in range(len(terms)):
            W[t][i][j] = mask >> t & 1
    return [(u, v, w) for (u, v, _), w in zip(terms, W)]


def left_rank(u):
    a = sum(u[i][0] << i for i in range(3))
    b = sum(u[i][1] << i for i in range(3))
    return 0 if a == b == 0 else (1 if a == 0 or b == 0 or a == b else 2)


def kerG_omega(m, terms):
    # u_bin = dim(ker Gamma ∩ F^Omega), ker Gamma = relations among output factors w_t
    r = len(terms)
    W = [vec_bits(w) for _, _, w in terms]
    omega = [t for t in range(r) if left_rank(terms[t][0]) == 2]
    # relations: kernel of the r x 3m matrix; dim ker restricted to Omega = |Omega| - rank(W_Omega)
    dimker = r - rank(W)
    return dimker, len(omega) - rank([W[t] for t in omega])


def main():
    print("types: rank one", sum(left_rank([[x >> (2*i) & 1, x >> (2*i+1) & 1] for i in range(3)]) == 1 for x in range(64)),
          "rank two", sum(left_rank([[x >> (2*i) & 1, x >> (2*i+1) & 1] for i in range(3)]) == 2 for x in range(64)))
    for m in range(1, 13):
        kd, tr, ok = kernel_check(m)
        print(f"m={m:2d} kernel dim of path map {kd}, target rank {tr}, targets in kernel {ok}")
        assert kd == tr == 3 * m and ok
    files = ['erkundung/katalog-export/bausteine/3x2x3-r15-z-hk3.json',
             'erkundung/katalog-export/bausteine/3x2x4-r20-z-hk4.json',
             'verfahren/3x2x5-r25-hk71.json', 'verfahren/3x2x6-r30-hk71.json',
             'verfahren/3x2x7-r35-hk71.json', 'verfahren/3x2x8-r40-hk71.json',
             'erkundung/katalog-export/bausteine/3x2x16-r79-gf2-binaryTerms16.json',
             'erkundung/katalog-export/bausteine/3x2x17-r84-gf2-terms17.json',
             'erkundung/katalog-export/bausteine/3x2x18-r89-gf2-binaryTerms18.json']
    rng = random.Random(12)
    flips_rebuilt = []
    for f in files:
        m, terms = load(f)
        r = len(terms)
        err = brent_direct(m, terms)
        rp, rq, ok = test(m, terms)
        om = sum(left_rank(u) == 2 for u, _, _ in terms)
        dk, uo = kerG_omega(m, terms)
        # S = ker Gamma equals the column space of the path matrix, so u needs no outputs:
        Y = [t for t in range(r) if left_rank(terms[t][0]) < 2]
        u_path = rq - rank([path_row(terms[t][0], terms[t][1], m) for t in Y])
        assert u_path == uo
        # negative controls: drop each term; flip one random bit of beta in each term
        drop_pass = sum(test(m, terms[:t] + terms[t+1:])[2] for t in range(r))
        flip_pass = 0
        for t in range(r):
            u, v, w = terms[t]
            v2 = [row[:] for row in v]
            l, j = rng.randrange(2), rng.randrange(m)
            v2[l][j] ^= 1
            new = terms[:t] + [(u, v2, w)] + terms[t+1:]
            if test(m, new)[2]:
                flip_pass += 1
                rec = outputs(m, new)
                assert rec is not None and brent_direct(m, rec) == 0
                flips_rebuilt.append(Path(f).name)
        print(f"{Path(f).name}: m={m} r={r} (5m{r-5*m:+d}) brent_errors={err} prod_rank={rp} path_rank={rq} "
              f"test={ok} |Omega|={om} |Y|={r-om} dim kerGamma={dk} dim(kerGamma∩F^Omega)={uo} u_from_paths={u_path} "
              f"drop-one passes={drop_pass}/{r} one-bit-flip passes={flip_pass}/{r}")
        assert err == 0 and ok and drop_pass == 0 and rp == r
        rec = outputs(m, terms)
        assert rec is not None and brent_direct(m, rec) == 0
    print("outputs rebuilt from the test alone and Brent-checked: all", len(files),
          "schemes and", len(flips_rebuilt), "passing bit-flips", flips_rebuilt)


if __name__ == '__main__':
    main()
