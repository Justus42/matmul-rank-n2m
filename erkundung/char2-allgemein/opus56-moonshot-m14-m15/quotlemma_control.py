"""Positive control for the quotient lemma (Q) on the known straight binary schemes.

(Q)  For every right subspace U <= W = F_2^m and every colour c' with the two
     other colours c, c'':  with U' = U + W_{c'},
        A (x) (W/U')  =  image(T_c) + image(T_c'')      (exact equality),
     hence 3 (m - dim U') <= dim(T_c mod A(x)U) + dim(T_c'' mod A(x)U).

Here W_c is the right span of the colour-c values of the Omega places and
T_c = span{ l_c(t) (x) rho_c(t) : t in Omega } (endpoint tensors).
Checks, for the schemes of length 5m-1 with m = 16, 17, 18:
  straightness (|Omega| = m+1, sum dim T_c = 2m-1, classes + V_0 = A(x)W),
  (Q) for U = 0 and for random U spanned by right values of random place sets
  and by random vectors.
"""
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FILES = {
    16: 'erkundung/katalog-export/bausteine/3x2x16-r79-gf2-binaryTerms16.json',
    17: 'erkundung/katalog-export/bausteine/3x2x17-r84-gf2-terms17.json',
    18: 'erkundung/katalog-export/bausteine/3x2x18-r89-gf2-binaryTerms18.json',
}


def rank(vs):
    B = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in B:
                v ^= B[h]
            else:
                B[h] = v
                break
    return len(B), B


def red(B, v):
    """Full reduction modulo the echelon basis B (canonical representative)."""
    for h in sorted(B, reverse=True):
        if v >> h & 1:
            v ^= B[h]
    return v


def load(m):
    d = json.load(open(ROOT / FILES[m]))
    terms = []
    for s in d['summanden']:
        u = [[int(x) for x in row] for row in s['u']]
        v = [[int(x) for x in row] for row in s['v']]
        terms.append((u, v))
    return terms


def colours(u, v, m):
    # colours v1 = e1, v2 = e2, v3 = e1+e2 of F_2^2; l_c = A v_c ; rho_c = B^T J v_c
    vc = [(1, 0), (0, 1), (1, 1)]
    out = []
    for a, b in vc:
        l = sum(((u[i][0] * a + u[i][1] * b) % 2) << i for i in range(3))
        # J v_c = (b, a)
        rho = sum(((v[0][k] * b + v[1][k] * a) % 2) << k for k in range(m))
        out.append((l, rho))
    return out


def ten(p, y, m):
    return sum(y << (i * m) for i in range(3) if p >> i & 1)


def main():
    rnd = random.Random(20261221)
    for m in (16, 17, 18):
        terms = load(m)
        r = len(terms)
        data = [colours(u, v, m) for u, v in terms]
        om = [t for t in range(r) if all(l for l, _ in data[t])]
        Tc = [[ten(data[t][c][0], data[t][c][1], m) for t in om] for c in range(3)]
        dimT = [rank(x)[0] for x in Tc]
        V0 = rank(sum(Tc, []))[0]
        cls = [ten(data[t][1][0], data[t][0][1], m) for t in om]
        full = rank(sum(Tc, []) + cls)[0]
        Wc = [[data[t][c][1] for t in om] for c in range(3)]
        print(f'm={m} r={r} |Omega|={len(om)} dimT={dimT} dimV0={V0} V0+classes={full} (3m={3*m})',
              'w_c=', [rank(x)[0] for x in Wc])
        assert len(om) == m + 1 and sum(dimT) == 2 * m - 1 == V0 and full == 3 * m
        bad = 0
        tests = 0
        for trial in range(400):
            kind = trial % 3
            if kind == 0:
                Ugen = []
            elif kind == 1:
                S = rnd.sample(om, rnd.randint(1, len(om) - 2))
                Ugen = [data[t][c][1] for t in S for c in range(2)]
            else:
                Ugen = [rnd.getrandbits(m) for _ in range(rnd.randint(1, m - 2))]
            dU, BU = rank(Ugen)
            for cp in range(3):
                c, cpp = [x for x in range(3) if x != cp]
                dUp, BUp = rank(Ugen + Wc[cp])
                # images of T_c, T_c'' in A (x) (W/U'): reduce right factors mod U'
                img = []
                for cc in (c, cpp):
                    for t in om:
                        l, y = data[t][cc]
                        img.append(ten(l, red(BUp, y), m))
                lhs = 3 * (m - dUp)
                got = rank(img)[0]
                # dims of T_c mod A(x)U
                def modU(cc):
                    return rank([ten(data[t][cc][0], red(BU, data[t][cc][1]), m) for t in om])[0]
                rhs = modU(c) + modU(cpp)
                tests += 1
                if got != lhs or lhs > rhs:
                    bad += 1
        print(f'  (Q) tests {tests}, violations {bad}')


if __name__ == '__main__':
    main()
