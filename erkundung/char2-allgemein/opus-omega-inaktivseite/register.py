"""Translate the u = 1 register rows (AGU, AG2) of 14.3/H6 into slot data.

Each register row is a class (theta, delta, n, mnew).  mnew is a bit mask of
rho'-classes (bit 0: rho' = 0, bit 1: rho' = 1).  A mask row carries no
inactive data, so a row is translated into the set of admissible inactive
tuples (rho', kappa, k0, j, b', rho'_in) allowed by the framework inputs
(Lemma S, Griesmer/Satz D, K4, dim J', exclusions of AGU and AG2), and for
each tuple the slot quantities s = 25 - b_in, v = 14 - j and the threshold

    tau = 7 - 7 v + 4 s

that sum_n d_n^in must reach for N6Omega + SLOT to exclude the tuple.
A row falls by N6Omega + SLOT with the trivial bound sum d^in >= 0 iff every
admissible tuple has tau <= 0.

Usage: python3 register.py [--lemma-k]
  --lemma-k     Klein bound in the form of NR 4.1 for rho'_in = 1, i.e.
                assuming K = K_loc + span(r_alpha) (OGL Lemma K, proved at
                u = 0 only); conditional, for orientation.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
AGU = os.path.join(HERE, '..', 'antigravity-14-3-h6-u-eins-zwei', 'ref', 't1_kmc_u1.txt')
AG2 = os.path.join(HERE, '..', 'antigravity-14-3-h6-u-eins-zwei-rest', 'ref', 't1p_kmc_u1.txt')

KLEIN_K = '--lemma-k' in sys.argv


def f(j):
    """Lemma S upper bounds f_j (taken over, AGU section 2)."""
    if j <= 11:
        return 2 * j - 1
    return {12: 22, 13: 24, 14: 27}[j]


def k0_range(kappa):
    """dim ker T: code of weight >= 9 (Satz D), Griesmer g(1,9)=9, g(2,9)=14."""
    if kappa <= 8:
        return [0]
    if kappa <= 13:
        return [0, 1]
    return [0, 1, 2]


KLEIN = []


def klein(kappa, k0, j, bp, rin):
    """Approach 1: Klein-type bound transferred to u = 1.

    sum d^in = 2 kappa - sum_n rank pr_{I_n} K, K = K_loc + extra.
    A local code vector touches at most three normals, an extra vector at
    most seven; the total is at most 2 kappa.  Tot' = 3 kappa - b'
    (the point relation lowers b_in = b' - rho'_in, not b'),
    Tot_loc = Tot' - k0, e = dim K - Tot_loc, dim K = 2 kappa - j."""
    tot = 3 * kappa - bp
    tot_loc = tot - k0
    e = 2 * kappa - j - tot_loc
    if e < 0:
        e = 0
    if KLEIN_K and rin == 1:
        # NR form under Lemma K (u = 0 Fall I, conditional here): the extra
        # part is spanned by the r_alpha, all in a-coordinates: at most kappa.
        return 2 * kappa - min(2 * kappa, 3 * tot_loc + min(kappa, 7 * e))
    return 2 * kappa - min(2 * kappa, 3 * tot_loc + 7 * e)


def tuples(rho, kmax, report):
    """Admissible inactive tuples for rho' in {0, 1}.

    report = 'AGU' or 'AG2' selects the exclusions in force."""
    dimG = 25 + rho          # dim G' = beta + rho'
    dimJ = dimG - 14         # s: G' -> X onto, X = F_2^14
    out = []
    for kappa in range(0, kmax + 1):
        for k0 in k0_range(kappa):
            for j in range(0, 15):
                if j > 2 * kappa:
                    continue
                for rin in ([0] if rho == 0 else [0, 1]):
                    for bp in range(0, dimG + 1):
                        b_in = bp - rin
                        if b_in < 0 or b_in > f(j) if j > 0 else b_in != 0:
                            continue
                        if bp - j < 0 or bp - j > dimJ:
                            continue
                        if bp - j < kappa - k0:       # rank T <= dim J'_in
                            continue
                        if b_in + kappa > 3 * j:      # K4 + B^E direct
                            continue
                        if bp > 3 * kappa - k0:       # b' = 3 kappa - Tot', Tot' >= k0
                            continue
                        # exclusions taken over
                        if rho == 0 and (j, b_in) == (13, 24):   # AGU 3.3 (Q_z)
                            continue
                        if rho == 1 and report == 'AG2' and kappa == 13:  # AG2 Satz 3
                            continue
                        s = 25 - b_in
                        v = 14 - j
                        tau = 7 - 7 * v + 4 * s
                        out.append((kappa, k0, j, bp, rin, s, v, tau))
                        KLEIN.append(klein(kappa, k0, j, bp, rin) >= tau)
    return out


def rows(path):
    res = []
    pat = re.compile(r'th=(\d) delta=(\d+) n=(\d) mnew=(\d) masks=(\d+)')
    with open(path) as fh:
        for line in fh:
            m = pat.search(line)
            if m:
                res.append(tuple(int(x) if i != 1 else x for i, x in enumerate(m.groups())))
    return res


def main():
    kmax = {'AGU': {0: 11, 1: 13}, 'AG2': {0: 11, 1: 12}}
    cache = {}
    for rep in ('AGU', 'AG2'):
        for rho in (0, 1):
            KLEIN.clear()
            T = tuples(rho, kmax[rep][rho], rep)
            cache[rep, rho] = T
            print(f'KLEIN report={rep} rho={rho} tuples_where_klein_bound_reaches_tau={sum(KLEIN)} of {len(T)}')
            for t, hit in zip(T, KLEIN):
                if hit:
                    print(f'  KLEIN_HIT (kappa,k0,j,b\',rho_in,s,v,tau)={t} klein={klein(*t[:5])}')
            if KLEIN_K:
                for t in [(8, 0, 12, 23, 1), (8, 0, 13, 24, 1), (9, 0, 13, 25, 1)]:
                    print(f'  NR_CHECK u=0 Fall I (kappa,k0,j,b\',rho_in)={t} klein={klein(*t)}')
            js = sorted({t[2] for t in T})
            print(f'TUPLES report={rep} rho={rho} kappa<={kmax[rep][rho]} count={len(T)} '
                  f'j={js[0]}..{js[-1]} min_tau={min(t[7] for t in T)} max_tau={max(t[7] for t in T)}')
            # minimal threshold per (j, s, v)
            seen = {}
            for (kappa, k0, j, bp, rin, s, v, tau) in T:
                key = (j, s, v, rin)
                seen.setdefault(key, [tau, 0])
                seen[key][1] += 1
            for (j, s, v, rin) in sorted(seen):
                tau, cnt = seen[j, s, v, rin]
                print(f'  rho={rho} rho_in={rin} j={j:2d} s={s:2d} v={v:2d} tau={tau:3d} '
                      f'(sum_n r_n^in >= {9 + 4 * rin}) tuples={cnt}')
    print()
    for rep, path in (('AGU', AGU), ('AG2', AG2)):
        R = rows(path)
        tot = 0
        fall = 0
        for (th, delta, n, mnew, masks) in R:
            tot += masks
            T = []
            for rho in (0, 1):
                if mnew >> rho & 1:
                    T += cache[rep, rho]
            falls = all(t[7] <= 0 for t in T)
            witness = min(T, key=lambda t: (t[7], -t[2]))
            fall += masks if falls else 0
            print(f'ROW {rep} th={th} delta={delta} n={n} mnew={mnew} masks={masks} '
                  f'tuples={len(T)} falls={int(falls)} min_tau={witness[7]} '
                  f'at(kappa,k0,j,b\',rho_in,s,v)={witness[:7]}')
        print(f'SUM {rep} masks={tot} falling_by_N6Omega_SLOT_alone={fall}')


if __name__ == '__main__':
    main()
