"""Compare the stored tensor with matrix multiplication over Q or F_p."""
from fractions import Fraction
from itertools import product
from math import lcm
from pathlib import Path
import json
import sys

from sympy import factorint, isprime


def verify(path, prime=0):
    data = json.loads(Path(path).read_text())
    n, p, m = (data[key] for key in ('n', 'p', 'm'))
    assert (n, p) == (4, 2) and (not prime or isprime(prime))
    assert data['rank'] == len(data['terms']) == {20: 127, 17: 108, 12: 76}[m]
    total = [0] * (n*p*p*m*n*m)
    denominator = 1
    for term in data['terms']:
        factors = []
        for key, rows, cols in [('alpha', n, p), ('beta', p, m), ('gamma', n, m)]:
            matrix = term[key]
            assert len(matrix) == rows and all(len(row) == cols for row in matrix)
            assert all(isinstance(s, str) for row in matrix for s in row)
            values = [Fraction(s) for row in matrix for s in row]
            denominator = lcm(denominator, *(v.denominator for v in values))
            if prime:
                values = [v.numerator * pow(v.denominator, -1, prime) % prime
                          for v in values]
            factors.append([(i, v) for i, v in enumerate(values) if v])
        for (i, a), (j, b), (k, c) in product(*factors):
            total[(i*p*m+j)*n*m+k] += a*b*c
    for i, h, j in product(range(n), range(p), range(m)):
        total[((i*p+h)*p*m+h*m+j)*n*m+i*m+j] -= 1
    bad = sum(bool(v % prime if prime else v) for v in total)
    print(path, prime or 'Q', 'rank', data['rank'], 'denominator primes',
          sorted(factorint(denominator)), 'violations', bad, '/', len(total))
    if bad:
        raise ValueError('Tensor mismatch')


if __name__ == '__main__':
    verify(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 0)
