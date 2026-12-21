"""Necessary integer conditions for hypothetical <3,2,m> schemes of length
r=(24m+x)/5 in the moving frame.  Enumerates defect profiles
(v,g,d,e,h*,n,s) and auxiliary dimensions.  This is NOT a search for
Brent decompositions; every surviving tuple only satisfies the listed
necessary inequalities.  Python 3, standard library only.

Usage:  python3 profile_m17.py [m x]      (default: 17 7, then 22 7)

Every filter carries a tag naming its source (see the report
erkundung/char2-allgemein/opus-m17-defekt.md, section 1):
  DIM     DIM1/DIM2 (SlopeDimensionsIntegrated.lean, quoted in all sources)
  K39     K39a/K39b growth (s>0 => v>=2, s>=2 => v>=3)
  P11     d=0 and FE => s=0
  D0LIN   d=0 => HP1 = H + a1 H + a2 H direct, 3n <= m
          (m12-Defektreduktion par.3; restprofile-9-11 (6))
  S3Y     s <= 3g+6d  (restprofile (16)/(7))
  SLOPE   weighted slope certificates quoted in m12-Defektreduktion 2.1
          char!=2: 15g+7v+128e+49h*+10a*+16T <= 67x-18m
          char 2 : 30g+15v+260e+100h*+15a*+30T+35pY <= 136x-36m
                    5g+2v+44e+17h*+2a*+5T+qY+5pY <= 23x-6m
  GROW    inner space I (restprofile-15-16 par.1) and the new (9,6,3)
          argument of the report, par.2.3
  AUX     auxiliary ranks, restprofile (7),(12),(15),(16), 15-16 (4),(5),(16),
          9-11 (3),(4),(6),(14)-(19), 9-11 par.5.1 saturation lemma
"""
import sys
from itertools import product


def scalar_profiles(m, x):
    """All (v,g,d,e,h,n,s) with DIM1/DIM2 and nonnegativity, plus the
    tags of the scalar filters that remove them (per characteristic)."""
    r5 = 24 * m + x
    assert r5 % 5 == 0
    r = r5 // 5
    out = []
    for v, g, d, e, h in product(range(x + 1), repeat=5):
        if v + g + 2 * d + 2 * e + h != x:
            continue
        z = 3 * m - 8 * x + 10 * g + 15 * d + 15 * e + 5 * h
        if z < 0 or z % 5:
            continue
        s = z // 5
        n = s + v
        common = []
        if s > 0 and v < 2:
            common.append('K39a')
        if s >= 2 and v < 3:
            common.append('K39b')
        if d == 0 and s != 0:
            common.append('P11')
        if d == 0 and 3 * n > m:
            common.append('D0LIN')
        if s > 3 * g + 6 * d:
            common.append('S3Y')
        if r - 3 * m - g < m:
            common.append('dimS<m')
        c0, c2 = [], []
        if 15 * g + 7 * v + 128 * e + 49 * h > 67 * x - 18 * m:
            c0.append('SLOPE558')
        if 30 * g + 15 * v + 260 * e + 100 * h > 136 * x - 36 * m:
            c2.append('SLOPE165')
        if 5 * g + 2 * v + 44 * e + 17 * h > 23 * x - 6 * m:
            c2.append('SLOPE626')
        out.append(((v, g, d, e, h, n, s), common, c0, c2))
    return r, out


def inner_options(m, r, pr):
    """Possible w=dim I and Hilbert pairs (k,L)=(dim HP1, dim HP2).
    Yields (w,k,L,tag) where tag is None for admissible pairs, else the
    reason for exclusion (only the first reason is recorded)."""
    v, g, d, e, h, n, s = pr
    rho = 6 * m - r + g                      # dim J^3_0
    dimS = r - 3 * m - g
    for w in range(s + 1):
        # 15-16 (7) with growth on H (n>=2): k <= 3v+w, k >= n+3
        if w == 1 and s < 3:
            yield w, None, None, 'GROW:w=1,s<3 (K35a)'; continue
        if w >= 2 and s < w + 3:
            yield w, None, None, 'GROW:w>=2,s<w+3'; continue
        if w >= 1 and s >= 4 and n <= 7:
            yield w, None, None, 'GROW:15-16(11)'; continue
        if w >= 2 and n <= 8:
            yield w, None, None, 'GROW:15-16(12)'; continue
        kmax = min(m, 3 * v + w, 3 * n)
        for k in range(n + 3, kmax + 1):
            # new (9,6,3) argument: w=3, I P1=V0, V0 P1=H, k=12
            if (n, s, w) == (9, 6, 3) and k == 12:
                yield w, k, None, 'GROW:new(9,6,3)'; continue
            lo = max(k, 3 * k - rho)
            hi = min(dimS, n + 5 * v, 3 * k - rho + h, 6 * v + w)
            if (n, s) == (7, 3) and w == 0:
                hi = min(hi, 18)      # 15-16 (25): dim WP3 <= 30-12
            if (n, s) == (7, 3) and w == 1 and k not in (12, 13):
                yield w, k, None, 'GROW:15-16(27)'; continue
            if w >= 1:
                hi = min(hi, 15 + 6 * (n - 6)) if n >= 6 else hi
            if lo > hi:
                yield w, k, None, 'HILB:empty L-range'; continue
            for L in range(lo, hi + 1):
                yield w, k, L, None


def aux_tuples(m, r, pr, char, w, k, L, strong=True):
    """Auxiliary ranks for d>=1.  Variables:
    q,p,eps,sig,nu,B,R,t   (restprofile notation)
    u=dim U, uS=dim(S cap U), aU=dim(A cap U), ab=dim{f in U: b0 f in U},
    dO=d_Omega, eo=dim EE|Omega, eta=dim(EE|Omega cap c1H+c2H).
    Yields (tuple, None) for survivors; with strong=False only the
    restprofile/15-16 core filters are used."""
    v, g, d, e, h, n, s = pr
    cap = g + 2 * d
    rho = 6 * m - r + g
    jH = 3 * n - k - 2 * s                    # 9-11 par.4
    dl = 0 if jH <= 2 else jH // 2           # dim D_lambda(H) - s, generic
    for q, p, eps, sig in product(range(g + d + 1), range(g + d + 1),
                                  range(cap + 1), range(cap + 1)):
        if p > min(q, sig) or sig > d + p or eps + sig > m:
            continue
        if s > 2 * (eps + sig):
            continue
        for nu, B, R, t in product(range(eps + 1), range(n + 1),
                                   range(min(eps, d) + 1), range(s + 1)):
            if B + R > min(n, eps + sig) or nu + sig > cap:
                continue                                     # (7),(12)
            if s > t + B or t > n - B:
                continue                                     # 15-16 (4)
            if 2 * s > 3 * B + min(d, 2 * R, 2 * nu):
                continue                                     # restprofile (16)
            if char != 2 and sig > eps - nu:
                continue                                     # 9-11 (3)
            if R == 0 and nu == 0 and B == 2 * t and s > t:
                continue                                     # Paket 14 lift
            if strong and eps + sig > B + R + h + dl:
                continue                                     # 9-11 (19)
            for u, uS, aU, ab, dO, eo, eta in product(
                    range(g + d + q + 1), range(d + q + 1), range(d + 1),
                    range(d + g + 1), range(d + 1), range(d + 1), range(d + 1)):
                # 9-11 (14)-(16)
                ell = g + d + q - u
                ell0 = g + dO + q - u
                if ell < 0 or ell0 < 0:
                    continue
                if not (max(0, u - g) <= uS <= min(u, d + q)):
                    continue
                if aU > min(d, uS) or ab > min(u, aU + g):
                    continue
                if d - aU > ell:
                    continue
                if R == 1 and d == 1 and d - aU > ell0:
                    continue
                if sig > uS or eps - nu > uS:
                    continue
                if p > uS - aU:
                    continue
                if not (max(0, sig + aU - uS) <= sig - p <= aU):
                    continue
                if eps + sig > 2 * u + ell0:
                    continue
                if nu > ell0:
                    continue
                qy_hi = min(ell0, 4 * nu + h)
                if nu > qy_hi:
                    continue
                if nu == 0 and (B > 2 * u - ab or R > ab):
                    continue
                if eo > min(d, 2 * R) or eta > eo:
                    continue
                if aU == d and eta:
                    continue
                if R == 1 and d == 1 and aU == 1 and eo != 1:
                    continue
                errmod = 0 if aU == d else eo
                if 2 * t > B + min(errmod, 2 * nu):
                    continue                                 # 9-11 par.3
                # 9-11 (6): dim K1(E) <= eta
                if 3 * (n - B) - eta > k:
                    continue
                # 15-16 (16): charfree kernel count
                if 6 * (n - B) > L + h + 3 * B + 3 * eta - s:
                    continue
                # old quadratic budget, 15-16 (5) / 9-11 (4)
                if char == 2:
                    delta = min(2 * v + B, 2 * (n - B), h + v + B)
                    # 15-16 par.3.2/3.3, valid for (n,s)=(7,3) at any m:
                    # w=0: diagonal evaluation onto HP2, dim D_H = 21-L (26)
                    # w=1: H = h0P2 + Fh', dim D_H <= min(6,24-L)   (28)
                    if strong and (n, s) == (7, 3):
                        delta = min(delta, 21 - L) if w == 0 else min(delta, 6, 24 - L)
                else:
                    delta = 0
                if 6 * (n - B) > L + qy_hi + 3 * eo + delta:
                    continue
                # 9-11 par.5.1 saturation lemma (needs minimality, s>0)
                if strong and d == 1 and nu == 0 and uS == u and 1 <= u <= 2 \
                        and B + R == 2 * u and s > 0:
                    continue
                if strong and d == 1 and u == 1 and ab == 1 and B == 1 \
                        and nu == 0 and s > 0:
                    continue
                yield (q, p, eps, sig, nu, B, R, t, u, uS, aU, ab, dO, eo, eta)


def run(m, x, verbose=True):
    r, profs = scalar_profiles(m, x)
    print(f'=== m={m}, x={x}, r={r}, dim K\'={r-3*m}, dim J={m} ===')
    survivors = {}
    for pr, common, c0, c2 in profs:
        for char in (2, 0):
            tags = common + (c2 if char == 2 else c0)
            key = (pr, char)
            if tags:
                survivors[key] = ('scalar', tags)
                continue
            opts = list(inner_options(m, r, pr))
            good = [(w, k, L) for w, k, L, tg in opts if tg is None]
            if not good:
                survivors[key] = ('grow', sorted({tg for *_, tg in opts}))
                continue
            aux = {}
            for w, k, L in good:
                tl = list(aux_tuples(m, r, pr, char, w, k, L))
                if tl:
                    aux[(w, k, L)] = tl
            if not aux:
                survivors[key] = ('aux', [])
            else:
                survivors[key] = ('open', aux)
    # print
    for char in (2, 0):
        print(f'--- char {"2" if char == 2 else "!=2"} ---')
        for pr, *_ in profs:
            st, info = survivors[(pr, char)]
            if st == 'scalar':
                if verbose:
                    print(f'  {pr} out  {",".join(info)}')
            elif st == 'grow':
                print(f'  {pr} out  {"; ".join(info)}')
            elif st == 'aux':
                print(f'  {pr} out  AUX (no auxiliary tuple)')
            else:
                nt = sum(len(v) for v in info.values())
                print(f'  {pr} OPEN  (w,k,L) classes={len(info)} aux tuples={nt}')
                byB = {}
                for (w, k, L), tl in sorted(info.items()):
                    for tup in tl:
                        q, p, eps, sig, nu, B, R, t, u, uS, aU, ab, dO, eo, eta = tup
                        byB.setdefault((w, B, R, nu, t), set()).add((k, L))
                for key2, kl in sorted(byB.items()):
                    print(f'      (w,B,R,nu,t)={key2}  (k,L) in {sorted(kl)}')
    return survivors


if __name__ == '__main__':
    if len(sys.argv) == 3:
        run(int(sys.argv[1]), int(sys.argv[2]))
    else:
        run(17, 7)
        print()
        run(22, 7)

