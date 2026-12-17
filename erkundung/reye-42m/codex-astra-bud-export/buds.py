"""Projective factor classes in the supplied decompositions."""
from collections import defaultdict, Counter
from fractions import Fraction
from functools import cache
from pathlib import Path
import json
import re
from sympy import GF

ROOT = Path(__file__).resolve().parents[2]


def sources():
    yield from sorted((ROOT / 'steigung-fuenf/pappus/claude/fable-pappus-p3').glob('reye*.json'))
    yield from sorted((ROOT / 'reye-42m/codex-astra-reye-127').glob('reye*.json'))
    yield from sorted((ROOT / 'katalog-export/bausteine').glob('*.json'))


def read(path):
    data = json.loads(path.read_text())
    match = re.search(r'gf(\d+)', path.name)
    p = int(match[1]) if match else 0
    if 'f2t' in path.name:
        field = GF(2).frac_field('t')
        t, = field.gens

        def poly(s):
            def monomial(x):
                if x in ('0', '1'):
                    return field(int(x))
                assert re.fullmatch(r't(\^\d+)?', x)
                return t if x == 't' else t ** int(x[2:])
            return sum(map(monomial, s.strip('()').split('+')), field.zero)

        @cache
        def value(s):
            a, _, b = s.partition('/')
            return poly(a) / poly(b or '1')
    elif p:
        value = lambda s: int(s) % p
    else:
        value = Fraction
    if 'terms' in data:
        terms, keys = data['terms'], ('alpha', 'beta', 'gamma')
    else:
        terms, keys = data['summanden'], 'uvw'
    return p, [[tuple(value(x) for row in term[k] for x in row)
                for k in keys] for term in terms]


def groups(terms, axis, p):
    classes = defaultdict(list)
    for i, term in enumerate(terms):
        v = term[axis]
        a = next(x for x in v if x)
        key = tuple(x * pow(a, -1, p) % p if p else x / a for x in v)
        classes[key].append(i)
    return list(classes.values())


if __name__ == '__main__':
    for path in sources():
        p, terms = read(path)
        print(path.name, *(dict(sorted(Counter(map(len, groups(terms, k, p))).items()))
                           for k in range(3)), flush=True)


def input_rank(terms, prime=1009):
    """Lower bound over Q by elimination after reduction modulo a prime."""
    basis = {}
    for u, v, _ in terms:
        row = [x.numerator * pow(x.denominator,-1,prime) % prime
               for a in u for b in v for x in [a*b]]
        for j, x in enumerate(row):
            if not x:
                continue
            if j not in basis:
                inv = pow(x,-1,prime)
                basis[j] = [y*inv % prime for y in row]
                break
            for k in range(j,len(row)):
                row[k] = (row[k]-x*basis[j][k]) % prime
    return len(basis)


if __name__ == '__main__':
    for path in sources():
        if '_q.json' in path.name or '-z2-' in path.name or '-z6-' in path.name:
            print(path.name, input_rank(read(path)[1]))
