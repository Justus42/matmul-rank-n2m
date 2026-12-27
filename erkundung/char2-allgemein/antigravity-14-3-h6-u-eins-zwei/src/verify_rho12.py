r"""Finite verification for the analytical bounds on rho' = 1 and rho' = 2 in H6
(profile 14.3, pi' = 2, all u in {0, 1, 2}, all k <= 4):

  1) Column multiplicities (z, a, b, c) of binary [14, 2, 9] and [15, 2, 9] codes.
  2) Lower bounds from (Q), Lemma B, and t_c <= 2 - j_c:
       rho'_c = 1 => w_c >= 7, beta_c >= 9, dim G'_c >= 10
       rho'_c = 2 => w_c >= 8, beta_c >= 12, dim G'_c >= 14
  3) Any two 3D subspaces H_1, H_2 of F2^k (k <= 4) satisfy
     |(H_1 \ {d_1}) intersect (H_2 \ {d_2}) intersect (F2^k \ {0})| >= 1,
     excluding two rank-3 affine kernel relations in different colours by f1 <= 1.
  4) Lemma S + Griesmer check excluding rho'_c = 2 for kappa0 >= 13.

Counter-test: --false-k5 checks k = 5 where worst-case overlap drops to 0.
"""
import sys
from itertools import combinations

def fS(j):
    if j == 0: return 0
    return {12: 22, 13: 24, 14: 27}.get(j, 2 * j - 1)

def griesmer(b, d=9):
    return sum((d + (1 << j) - 1) >> j for j in range(b))

def check_codes():
    for n in (14, 15):
        sols = []
        for z in range(n):
            for a in range(n):
                for b in range(a, n):
                    c = n - z - a - b
                    if c < b: continue
                    if a + b >= 9 and a + c >= 9 and b + c >= 9:
                        sols.append((z, a, b, c))
        print(f'code [{n},2,9] column types (z,a,b,c): {sols}')
    assert griesmer(2) == 14 and griesmer(3) == 17

def check_Q_bounds():
    for rc in (1, 2):
        min_w, min_b, min_G = 99, 99, 99
        for j in (0, 1, 2):
            for t in range(0, 2 - j + 1):
                for w in range(1, 15):
                    for beta in range(w + 2 * rc, 25):
                        if beta > fS(w): continue
                        if 3 * (w + t) - beta + j < 17: continue
                        min_w = min(min_w, w)
                        min_b = min(min_b, beta)
                        min_G = min(min_G, beta + rc)
        print(f'Q+LemmaB rho_c={rc}: min_w={min_w} min_beta={min_b} min_dimG={min_G}')
        if rc == 1: assert (min_w, min_b, min_G) == (7, 9, 10)
        if rc == 2: assert (min_w, min_b, min_G) == (8, 12, 14)

def check_affine_overlap(include_k5=False):
    ks = [3, 4, 5] if include_k5 else [3, 4]
    for k in ks:
        vecs = list(range(1, 1 << k))
        seen = set(); subs = []
        for a, b, c in combinations(vecs, 3):
            s = frozenset({a, b, c, a^b, a^c, b^c, a^b^c})
            if len(s) == 7 and s not in seen:
                seen.add(s); subs.append(s)
        min_ov = 99
        for i in range(len(subs)):
            for j in range(i, len(subs)):
                ov = max(0, len(subs[i] & subs[j]) - 2)
                if ov < min_ov: min_ov = ov
        print(f'affine_overlap k={k}: subs={len(subs)} min_nonzero_overlap={min_ov}')
        if k <= 4: assert min_ov >= 1

def check_kappa_lemmaS():
    for s in range(0, 10):
        b = 27 - s
        for j in range(1, 15):
            if b > fS(j): continue
            dj = b - j
            k_min = max(0, 13 - dj)
            if k_min >= 2: continue
            dim_Lc_max = 13 - (14 - s)
            print(f'rho_c=2 kappa0=13 s*={s} b={b} j={j} dJ={dj} k_min={k_min} dimLc_max={dim_Lc_max}')
            assert dim_Lc_max < max(1, k_min)

if __name__ == '__main__':
    check_codes()
    check_Q_bounds()
    check_affine_overlap(include_k5='--false-k5' in sys.argv)
    check_kappa_lemmaS()
    print('ALL CHECKS OK')
