"""Block 2: the linear algebra of steps 1 and 2, exhaustively on small models.

Model: F = GF(p) (p = 3, 5), n coordinates, two diagonal multipliers D1, D2
with random entries.  For EVERY subspace U of F^n (all reduced row echelon
forms) with M = U + D1 U + D2 U of dimension dim U + 1:
  step 1: if the transitions lambda_i : U -> M/U are independent, both D_i
          map M into M;
  step 2: otherwise there is a combination D = s D1 + t D2, (s, t) != 0, with
          D U in U (zero transition), and then D M in M.
(If both transitions vanish, M = U, which is excluded by dim M = dim U + 1.)
"""
import itertools
import random
import sys


def rref_rank(rows, p):
    rows = [list(r) for r in rows]
    rk = 0
    n = len(rows[0]) if rows else 0
    for col in range(n):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] % p), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][col], p - 2, p)
        rows[rk] = [(x * inv) % p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col] % p:
                f = rows[i][col]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def subspaces(n, k, p):
    """All k-dim subspaces of GF(p)^n as RREF bases."""
    for piv in itertools.combinations(range(n), k):
        free = [(i, j) for i in range(k) for j in range(n) if j > piv[i] and j not in piv]
        for vals in itertools.product(range(p), repeat=len(free)):
            rows = [[0] * n for _ in range(k)]
            for i in range(k):
                rows[i][piv[i]] = 1
            for (i, j), v in zip(free, vals):
                rows[i][j] = v
            yield rows


def contains(basis, vecs, p):
    r = rref_rank(basis, p)
    return all(rref_rank(basis + [v], p) == r for v in vecs)


def mul(d, v, p):
    return [(a * b) % p for a, b in zip(d, v)]


def run(p, n, rng, trials):
    stats = {"U": 0, "gap1": 0, "indep": 0, "prop": 0, "fail": 0}
    for _ in range(trials):
        D1 = [rng.randrange(p) for _ in range(n)]
        D2 = [rng.randrange(p) for _ in range(n)]
        for k in range(1, n):
            for U in subspaces(n, k, p):
                stats["U"] += 1
                M = U + [mul(D1, u, p) for u in U] + [mul(D2, u, p) for u in U]
                dM = rref_rank(M, p)
                if dM != k + 1:
                    continue
                stats["gap1"] += 1
                # transitions: lambda_i(u) = class of D_i u in M/U (1-dim)
                # represent as the 0/1 vector "D_i u_j not in U" up to scalar:
                # compute coordinates via a vector m0 in M \ U
                Mb = [r for r in M]
                m0 = next(v for v in Mb if rref_rank(U + [v], p) == k + 1)

                def lam(Di):
                    out = []
                    for u in U:
                        x = mul(Di, u, p)
                        # find c with x - c m0 in U
                        for c in range(p):
                            if contains(U, [[(a - c * b) % p for a, b in zip(x, m0)]], p):
                                out.append(c)
                                break
                        else:
                            raise AssertionError
                    return out
                l1, l2 = lam(D1), lam(D2)
                indep = rref_rank([l1, l2], p) == 2
                if indep:
                    stats["indep"] += 1
                    ok = contains(Mb, [mul(D1, x, p) for x in Mb] + [mul(D2, x, p) for x in Mb], p)
                else:
                    stats["prop"] += 1
                    ok = False
                    for s, t in itertools.product(range(p), repeat=2):
                        if (s, t) == (0, 0):
                            continue
                        D = [(s * a + t * b) % p for a, b in zip(D1, D2)]
                        if contains(U, [mul(D, u, p) for u in U], p):
                            ok = contains(Mb, [mul(D, x, p) for x in Mb], p)
                            break
                stats["fail"] += not ok
    return stats


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
    for p, n, trials in ((3, 4, 6), (3, 5, 2), (5, 4, 2)):
        print("GF(%d), n=%d, %d multiplier pairs:" % (p, n, trials), run(p, n, rng, trials))


if __name__ == "__main__":
    main()
