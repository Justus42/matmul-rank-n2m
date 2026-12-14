#!/usr/bin/env python3
"""Samples for Satz Z (erkundung/claude-425-teilsymmetrien.md, Section 3).

Claim: if (A_t, B_t) satisfy (SN) over the algebraic closure and no A_t is 0,
then every space Mhat with  Mhat * a(X) in b(Y) + F*theta  has
dim Mhat <= m - n + 2, and <= m - n + 1 if theta lies in b(Y).
For fixed theta the largest such space is the linear space
  T(theta) = { mu : mu * a(e_i) in b(Y) + F*theta for all i },
so the claim is  max_theta dim T(theta) <= m - n + 2.  Over F_p we run through
every class of theta in F_p^r / b(Y) (up to scalars).  dim T(theta) does not
change under field extension, so each F_p-rational theta is a genuine test.

Models: moment curves A_t = (1, s, .., s^(n-1)), B_t = (1, s, .., s^(m-1)) and
random point configurations; (SN) over the closure is checked combinatorially
(no S with rk A_S < n and rk B_(complement) < m).  The proof uses nothing about
a decomposition besides (SN) and A_t != 0, so these models are admissible."""
import itertools
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib425 import rank, nullspace


def sn_closure(A, B, n, m, p):
    r = len(A)
    if rank(A, p) < n or rank(B, p) < m or any(not any(a) for a in A):
        return False
    seen = set()
    for idx in itertools.combinations(range(r), n - 1):
        M = [A[i] for i in idx]
        if rank(M, p) < n - 1:
            continue
        nv = nullspace(M, p)[0]
        S = frozenset(t for t in range(r) if sum(x * y for x, y in zip(A[t], nv)) % p == 0)
        if S in seen:
            continue
        seen.add(S)
        comp = [B[t] for t in range(r) if t not in S]
        if not comp or rank(comp, p) < m:
            return False
    return True


def projective_points(k, p):
    """representatives of nonzero vectors of F_p^k up to scalars."""
    for v in itertools.product(range(p), repeat=k):
        nz = next((x for x in v if x), None)
        if nz == 1:
            yield list(v)


def max_T(A, B, n, m, p):
    r = len(A)
    bY = [[B[t][k] for t in range(r)] for k in range(m)]          # basis rows of b(Y)
    ann = nullspace(bY, p)                                        # (r-m) x r : annihilator
    # coordinates of F^r / b(Y): c -> ann c ; theta ranges over the quotient
    k = len(ann)
    # pick lifts: solve ann * theta = given class; use a complement basis
    # complement basis: columns not pivots of rref(bY)
    from lib425 import rref
    _, piv = rref(bY, p)
    comp = [c for c in range(r) if c not in piv]                  # r - m coordinates
    assert len(comp) == k
    def T_dim(extra_rows):
        rows = []
        for i in range(n):
            ai = [A[t][i] for t in range(r)]
            for row in extra_rows:
                rows.append([row[t] * ai[t] % p for t in range(r)])
        return r - rank(rows, p)
    best0 = T_dim(ann)                                            # theta in b(Y)
    best, arg = best0, None
    for cls in projective_points(k, p):
        theta = [0] * r
        for c, v in zip(comp, cls):
            theta[c] = v
        annt = nullspace(bY + [theta], p)
        d = T_dim(annt)
        if d > best:
            best, arg = d, cls
    return best0, best


def moment(n, m, svals, p):
    A = [[pow(s, i, p) for i in range(n)] for s in svals]
    B = [[pow(s, k, p) for k in range(m)] for s in svals]
    return A, B


def run_case(name, n, m, r, p, A, B):
    sn = sn_closure(A, B, n, m, p)
    b0, b1 = max_T(A, B, n, m, p)
    ok = (b0 <= m - n + 1) and (b1 <= m - n + 2)
    print(f'{name:20s} | {n} {m} {r:2d} {p:2d} | {sn} | {b0} [{m-n+1}] | {b1} [{m-n+2}]'
          + ('' if ok else '   <-- exceeds bound'), flush=True)
    return (not ok) and sn


def random_sn(n, m, r, p, rng, maxtry=4000, moment_A=False, moment_B=False):
    for _ in range(maxtry):
        A = moment(n, m, list(range(r)), p)[0] if moment_A else \
            [[rng.randrange(p) for _ in range(n)] for _ in range(r)]
        B = moment(n, m, list(range(r)), p)[1] if moment_B else \
            [[rng.randrange(p) for _ in range(m)] for _ in range(r)]
        if sn_closure(A, B, n, m, p):
            return A, B
    return None


def main():
    rng = random.Random(11)
    print('model | n m r p | SN(closure) | max dim T(theta in b(Y)) [bound m-n+1] |'
          ' max dim T(theta) [bound m-n+2]', flush=True)
    viol = 0
    for (n, m, r, p) in [(4, 5, 8, 11), (4, 5, 9, 11), (4, 5, 9, 13), (4, 5, 10, 11),
                         (3, 4, 7, 7), (3, 5, 8, 11), (4, 6, 10, 11)]:
        A, B = moment(n, m, list(range(r)), p)
        viol += run_case('moment', n, m, r, p, A, B)
    for (n, m, r, p, cnt, ma, mb, lab) in [
            (4, 5, 8, 13, 6, False, False, 'random'),
            (4, 5, 9, 11, 4, False, False, 'random'),
            (3, 4, 7, 11, 4, False, False, 'random'),
            (4, 5, 9, 11, 3, True, False, 'moment A, random B'),
            (4, 5, 9, 11, 3, False, True, 'random A, moment B')]:
        for _ in range(cnt):
            got = random_sn(n, m, r, p, rng, moment_A=ma, moment_B=mb)
            if got is None:
                print(f'{lab:20s} | {n} {m} {r:2d} {p:2d} | no SN configuration found', flush=True)
                break
            viol += run_case(lab, n, m, r, p, *got)
    print('violations among SN models:', viol, flush=True)


if __name__ == '__main__':
    main()
