"""Calibration: Brent equations for <3,2,m> of length r over F2 as SAT (CaDiCaL via python-sat).

By the path criterion (kriterium.py) this is equivalent to Astra's residual test:
output variables gamma_t exist iff rank(products) - rank(paths) = 3m.
Usage: python3 sat_klein.py m r [omega] [--links FILE [--drop t]]   (wrap in coreutils timeout)
  omega (optional): exact number of rank-two left factors.
Symmetry breaking: left factors nonzero and lexicographically nondecreasing.
"""
import sys, time
from itertools import product
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
import kriterium


def main():
    args = sys.argv[1:]
    fixed = None
    if '--links' in args:
        # fix the left factors to those of a known scheme (file relative to repo root);
        # optional --drop t removes term t first
        f = args[args.index('--links') + 1]
        drop = int(args[args.index('--drop') + 1]) if '--drop' in args else None
        _, known = kriterium.load(f)
        fixed = [u for t, (u, _, _) in enumerate(known) if t != drop]
        args = args[:args.index('--links')]
    m, r = int(args[0]), int(args[1])
    omega = int(args[2]) if len(args) > 2 else None
    if fixed is not None:
        assert len(fixed) == r
    pool = IDPool()
    A = [[pool.id(('a', t, x)) for x in range(6)] for t in range(r)]       # alpha[i][k] at x=2i+k
    B = [[pool.id(('b', t, y)) for y in range(2 * m)] for t in range(r)]   # beta[l][j] at y=l*m+j
    G = [[pool.id(('g', t, z)) for z in range(3 * m)] for t in range(r)]   # gamma[i][j] at z=i*m+j
    cls = []

    def AND(lits, key):
        v = pool.id(key)
        for l in lits:
            cls.append([-v, l])
        cls.append([v] + [-l for l in lits])
        return v

    def XOR2(x, y, key):
        v = pool.id(key)
        cls.extend([[-v, x, y], [-v, -x, -y], [v, -x, y], [v, x, -y]])
        return v

    AB = {(t, x, y): AND([A[t][x], B[t][y]], ('ab', t, x, y)) for t in range(r) for x in range(6) for y in range(2 * m)}
    for x, y, z in product(range(6), range(2 * m), range(3 * m)):
        i, k = divmod(x, 2)
        l, j = divmod(y, m)
        i2, j2 = divmod(z, m)
        target = int(k == l and i == i2 and j == j2)
        acc = None
        for t in range(r):
            p = AND([AB[t, x, y], G[t][z]], ('abg', t, x, y, z))
            acc = p if acc is None else XOR2(acc, p, ('x', t, x, y, z))
        cls.append([acc] if target else [-acc])
    for t in range(r):
        cls.append(A[t]); cls.append(B[t]); cls.append(G[t])
    if fixed is not None:
        for t in range(r):
            for x in range(6):
                v = fixed[t][x // 2][x % 2]
                cls.append([A[t][x] if v else -A[t][x]])
    # lex order alpha_t <= alpha_{t+1}, most significant bit x=0 (only without fixed left factors)
    for t in range(r - 1 if fixed is None else 0):
        eq_prev = None
        for x in range(6):
            a, b = A[t][x], A[t + 1][x]
            # if all previous equal then a <= b
            c = [-a, b] + ([-eq_prev] if eq_prev else [])
            cls.append(c)
            e = pool.id(('eq', t, x))
            # e <-> eq_prev and (a == b)
            base = [eq_prev] if eq_prev else []
            if eq_prev:
                cls.append([-e, eq_prev])
            cls.extend([[-e, -a, b], [-e, a, -b]])
            cls.append([e, a, b] + ([-eq_prev] if eq_prev else []))
            cls.append([e, -a, -b] + ([-eq_prev] if eq_prev else []))
            eq_prev = e
    if omega is not None:
        # rank-two indicator: columns a=(x0,x2,x4), b=(x1,x3,x5) independent
        R2 = []
        for t in range(r):
            ca = [A[t][0], A[t][2], A[t][4]]
            cb = [A[t][1], A[t][3], A[t][5]]
            v = pool.id(('r2', t))
            # v <-> a!=0 and b!=0 and a!=b
            d = [XOR2(ca[i], cb[i], ('d', t, i)) for i in range(3)]
            cls.extend([[-v] + ca, [-v] + cb, [-v] + d])
            # not v -> a==0 or b==0 or a==b : encode v from the three nonzero conditions
            za, zb, zd = pool.id(('za', t)), pool.id(('zb', t)), pool.id(('zd', t))
            for lits, zz in ((ca, za), (cb, zb), (d, zd)):
                cls.append([zz] + lits)            # all zero -> zz
                for l in lits:
                    cls.append([-zz, -l])          # zz -> all zero
            cls.append([v, za, zb, zd])
            R2.append(v)
        card = CardEnc.equals(lits=R2, bound=omega, vpool=pool, encoding=EncType.seqcounter)
        cls.extend(card.clauses)
    nv = pool.top
    tag = f" links={'fest' if fixed else 'frei'}"
    print(f"m={m} r={r} omega={omega}{tag} vars={nv} clauses={len(cls)} start", flush=True)
    s = Cadical153(bootstrap_with=cls)
    t0 = time.time()
    res = s.solve()   # time limit: external (run.sh, coreutils timeout)
    dt = time.time() - t0
    status = {True: 'SAT', False: 'UNSAT'}[res]
    extra = ''
    if res:
        mod = set(l for l in s.get_model() if l > 0)
        al = [[int(A[t][x] in mod) for x in range(6)] for t in range(r)]
        om = sum(1 for a in al if (a[0] or a[2] or a[4]) and (a[1] or a[3] or a[5]) and
                 (a[0], a[2], a[4]) != (a[1], a[3], a[5]))
        bl = [[[int(B[t][l * m + j] in mod) for j in range(m)] for l in range(2)] for t in range(r)]
        gl = [[[int(G[t][i * m + j] in mod) for j in range(m)] for i in range(3)] for t in range(r)]
        terms = [([[al[t][2 * i + k] for k in range(2)] for i in range(3)], bl[t], gl[t]) for t in range(r)]
        err = kriterium.brent_direct(m, terms)
        rp, rq, ok = kriterium.test(m, terms)
        assert err == 0 and ok
        extra = f' |Omega|={om} brent_errors={err} prod_rank={rp} path_rank={rq} path_test={ok}'
    print(f"m={m} r={r} omega={omega}{tag} vars={nv} clauses={len(cls)} {status} {dt:.1f}s{extra}", flush=True)
    s.delete()


if __name__ == '__main__':
    main()
