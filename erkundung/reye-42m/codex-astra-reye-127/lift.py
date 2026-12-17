"""Reconstruct a design with new small integral weights."""
import random
import sys
import exact
import exactp
from exactseq import primitive, SO
from analyze import read, terms, build
from sympy import factorint


def sample(lines, caps, e, seed):
    rng = random.Random(seed)
    dims = [lines.count(l) for l in range(16)] + [e-k for k in caps]
    adj = [[16+c for c in s] for s in SO]
    adj += [[l for l in range(16) if c in SO[l]] for c in range(12)]
    left = {i for i, d in enumerate(dims) if d}
    order = []
    while left:
        i = min(i for i in left if dims[i]+sum(dims[j] for j in adj[i] if j in left) <= e)
        order.append(i)
        left.remove(i)
    basis = [[] for _ in dims]
    for i in reversed(order):
        space = exact.nullspace([v for j in adj[i] for v in basis[j]], e)
        if len(space) == dims[i]:
            basis[i] = [primitive(v) for v in space]
        else:
            for _ in range(20):
                coeff = rng.choices([-1, 0, 1], k=len(space))
                v = primitive([sum(a*x for a, x in zip(coeff, col)) for col in zip(*space)])
                if exact.rank(basis[i]+[v]) > len(basis[i]):
                    basis[i].append(v)
                if len(basis[i]) == dims[i]:
                    break
        if len(basis[i]) != dims[i]:
            return
    return [basis[l].pop() for l in lines]


def valid(lines, weights, e, p):
    K = build(terms(lines, [[x % p for x in v] for v in weights]), e, p)
    return K['z'] == 0 and 3*K['m'] == 2*len(lines)-e and K['D'] == 4*(len(lines)+e)//3


class GrowingRank:
    """Reuse the accepted prefix of Fable's greedy basis in memory."""
    def __init__(self):
        self.prefix = []
        self.rows = {}

    def __call__(self, matrix):
        assert matrix[:len(self.prefix)] == self.prefix
        for row in matrix[len(self.prefix):]:
            v = row[:]
            for i, u in self.rows.items():
                if v[i]:
                    v = [x-v[i]*y for x, y in zip(v, u)]
            if any(v):
                j = next(i for i, x in enumerate(v) if x)
                self.rows[j] = [x/v[j] for x in v]
                self.prefix.append(row)
        return len(self.rows)


def generate(path, seed, p):
    _, z, lines, caps, w = list(read(path))[-1]
    assert not z
    e = len(w[0])
    if p:
        weights = w
        assert valid(lines, weights, e, p)
    while not p:
        weights = sample(lines, caps, e, seed)
        if weights and valid(lines, weights, e, p or 10007):
            break
        seed += 1
    print(path, 'seed', seed, 'field', p or 'Q', 'weights', weights, flush=True)
    ns = exactp.make(p) if p else vars(exact)
    if p:
        weights = [[x % p for x in v] for v in weights]
    original = ns['rank']
    try:
        ns['rank'] = GrowingRank()
        m, alg = ns['kernel_to_algorithm'](terms(lines, weights), e)
    finally:
        ns['rank'] = original
    assert 3*m == 2*len(lines)-e
    primes = set()
    if not p:
        for term in alg:
            for matrix in term:
                for row in matrix:
                    for x in row:
                        primes.update(factorint(x.denominator))
    field = f'gf{p}' if p else 'q'
    out = f'reye_4x2x{m}_r{len(alg)}_{field}.json'
    print(out, 'denominator primes', sorted(primes), flush=True)
    ns['dump'](alg, 4, m, out, dict(field=field, lines=lines, weights=weights,
                                    seed=seed, denominator_primes=sorted(primes)))


if __name__ == '__main__':
    generate(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv)>3 else 0)
