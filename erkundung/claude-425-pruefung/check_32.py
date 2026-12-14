#!/usr/bin/env python3
"""Fetch the 32-product scheme for <2,4,5> from the FMM catalogue
(fmm.univ-lille.fr, source cited there: Novikov et al., AlphaEvolve,
arXiv:2506.13131), verify it exactly over Q, convert it to <4,2,5>, verify
again, and determine the coefficient ring (denominators).  The scheme file is
downloaded at run time and not stored in the repo; its SHA-256 is printed."""
import bz2
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib425 import (fetch, parse_maple_tensor, brent_defect, to_format,
                    denominators)

CACHE = os.environ.get('FMM_CACHE', '/tmp/fmm-cache')
URL = 'https://fmm.univ-lille.fr/2x4x5_tensor.mpl.bz2'


def load_32():
    raw, sha = fetch(URL, CACHE)
    text = bz2.decompress(raw).decode()
    dims, triads = parse_maple_tensor(text)
    return dims, triads, sha


def to_425(dims, triads):
    return to_format(dims, triads, (4, 2, 5))


if __name__ == '__main__':
    dims, triads, sha = load_32()
    print('source', URL, 'sha256(bz2)', sha)
    print('format', dims, 'products', len(triads))
    print('exact Brent defect over Q (catalogue format):', brent_defect(dims, triads))
    d425, t425 = to_425(dims, triads)
    print('converted format', d425, 'defect:', brent_defect(d425, t425))
    den = denominators(triads)
    print('lcm of denominators:', den)
    vals = sorted({v for tr in triads for M in tr for row in M for v in row})
    print('coefficient set:', [str(v) for v in vals])
    # Per-term 2-adic content: can a rescaling of single terms remove the 2s?
    def v2(q):
        q = Fraction(q)
        if q == 0:
            return 99
        k, num, den = 0, q.numerator, q.denominator
        while num % 2 == 0:
            num //= 2; k += 1
        while den % 2 == 0:
            den //= 2; k -= 1
        return k
    neg = 0
    for U, V, Wm in triads:
        s = sum(min(v2(x) for row in M for x in row) for M in (U, V, Wm))
        neg += s < 0
    print('terms whose total 2-adic content is negative (no rescaling of the'
          ' term alone makes it 2-integral):', neg, 'of', len(triads))
    # check modulo several odd primes: identity over Z[1/2] reduces mod p
    for p in (3, 5, 7, 11, 13):
        bad = 0
        a, b, c = d425
        for i in range(a):
            for j in range(b):
                for j2 in range(b):
                    for k in range(c):
                        for k2 in range(c):
                            for i2 in range(a):
                                want = 1 if (j == j2 and k == k2 and i == i2) else 0
                                s = sum(U[i][j] * V[j2][k] * Wm[k2][i2] for U, V, Wm in t425)
                                s = s.numerator * pow(s.denominator, p - 2, p) % p
                                bad += (s - want) % p != 0
        print(f'defect mod {p}:', bad)
