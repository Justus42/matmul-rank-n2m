# Count, for <4,2,m> at length 6m+2, the profiles (rho, l, h, delta, s) that admit additional
# quantities (t, upsilon, Delta, gamma, eps) satisfying exactly the conditions of
# erkundung/n2n/chatgpt-familie-4m-einheitlich.md: (ZB), (Lmin), (PZ+_m) with Lemma 2, and the
# special cases at Delta <= 1 (eps = 0 slice; at Delta = 0 constant R_z and strict (RH) on V = X).
# No (HK), no assumption on D_0. Then compare with the column "roh" of opus-familie-4m-yang2.md,
# recomputed with erkundung/n2n/opus-familie-4m-programme/familie.py (read only).
#
# Usage, in this folder:  python3 -I zaehlung.py [m ...]      (default m = 11..15, plus checks 16..30)
import sys, os
from collections import Counter, defaultdict

def p_low(s):                         # lower bound p for p_* = dim U_* (G9)
    return 0 if s == 0 else 3 if s == 1 else 5

def ceil_half(x):
    return -(-x // 2)

def zb_ts(m, P, defin=True, eta=False):
    """integers t with (ZB) and (Lmin); defin=True adds the definitional bounds h <= min(3k,3l), t <= k."""
    r, l, h, d, s = P
    k = m - s; j = k - r; q0 = l - r; p = p_low(s); ups = l + 6 - h
    if not (0 <= r <= k and 0 <= d and r <= l <= m + 2 and h >= 0):
        return []
    if defin and h > min(3*k, 3*l):
        return []
    if ups < 0: return []                                   # 0 <= upsilon (G4, also (SB))
    if j > 2*d or d > 2*j: return []                        # j <= 2 delta, delta <= 2 j
    if d > 3: return []                                     # delta <= 3 (report section 2)
    if q0 > 2*r - max(d, j): return []                      # (B+) first
    if s >= 2 and d == 1 and q0 > 2*r - 4: return []        # image line invariance
    if l < 3*r + 2*d - 12 + 2*ups: return []                # (Lmin), implied, kept explicitly
    out = []
    for t in range(0, r + 1):                               # 0 <= t <= rho
        if defin and t > k: continue
        if h < 2*r + d + t or q0 > 2*t: continue            # (S_t), q0 <= 2t
        if 2*q0 > 3*t + k - p: continue                     # (C+) first
        if p > 3*(k - t): continue                          # (C+) second
        out.append(t)
    return out

def slice_ok(m, P, eps_max):
    """(PZ+-a) for some slice with 0 <= eps <= eps_max: q+eps >= ceil(m/2), 0 <= l-q <= 4rho-2m+4eps, 0 <= q <= rho."""
    r, l = P[0], P[1]
    return any(q + e >= ceil_half(m) and 0 <= l - q <= 4*r - 2*m + 4*e
               for e in range(eps_max + 1) for q in range(r + 1))

def states(m, P, eta=False, mode='full'):
    """admissible (Delta, gamma, eps_max) for profile P; Delta >= 3 has no test in the report.
    mode 'full': as in the report; 'noRH': without the strict (RH) on X at Delta = 0;
    'plain': without both special cases at Delta <= 1 (only eps <= Delta - gamma);
    'fr': 'full' plus the first (RH) inequality on V = X at Delta = 0, i.e. 4s <= m (not used in the report)."""
    r, l, h, d, s = P
    ups = l + 6 - h; lam = m + 2 - l
    out = []
    for D in range(ups + 1):
        if eta:                                             # optional: eta1 <= 3l-h, eta2 <= 4 lambda
            rest = ups - D
            if not any(a <= 3*l - h and rest - a <= 4*lam for a in range(rest + 1)):
                continue
        if D >= 3:
            out.append((D, None, None)); continue
        for g in range(D + 1):
            dd = D - g
            if D <= 1 and mode != 'plain':
                if not slice_ok(m, P, 0): continue          # Lemma 2: eps = 0 slice at Delta <= 1
                if mode in ('full', 'fr') and D == 0 and not (3*m - l < 3*r): continue
                if mode == 'fr' and D == 0 and not (4*s <= m): continue # R_z constant, strict (RH) on X
                out.append((D, g, 0))
            else:
                if not slice_ok(m, P, dd): continue         # Lemma 2: eps <= d = Delta - gamma
                out.append((D, g, dd))
    return out

def universe(m):
    for s in range(m + 1):
        k = m - s
        for r in range(k + 1):
            j = k - r
            for d in range(min(2*j, 3) + 1):
                for l in range(r, m + 3):
                    for h in range(0, l + 7):
                        yield (r, l, h, d, s)

def rest(m, defin=True, eta=False, use_states=True, mode='full'):
    base, res = {}, {}
    for P in universe(m):
        ts = zb_ts(m, P, defin)
        if not ts: continue
        base[P] = ts
        if not use_states:
            res[P] = ts; continue
        st = states(m, P, eta, mode)
        if st: res[P] = (ts, st)
    return base, res

def by_slack(Ps):
    c = Counter(P[1] + 6 - P[2] for P in Ps)
    return [c.get(v, 0) for v in range(max(c) + 1)] if c else []

def fmt_states(st):
    dd = defaultdict(set)
    for D, g, e in st:
        dd[D].add(g)
    return ' '.join(f'D{D}:g{sorted(x for x in gs if x is not None)}' if D <= 2 else f'D{D}:no test'
                    for D, gs in sorted(dd.items()))

def familie_rest(m, variant):
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(here, '..', 'opus-familie-4m-programme'))
    import familie as F
    base = F.base_fast(m, variant)
    return base, F.rest_of(m, base)

def main(ms):
    for m in ms:
        base, res = rest(m)
        print(f'm={m:2d}  (ZB)+(Lmin): {len(base):4d} profiles, slack {by_slack(base)};'
              f'  with (PZ+_m), Lemma 2, Delta<=1 cases: {len(res):3d}, slack {by_slack(res)}')
        for P in sorted(res):
            ts, st = res[P]
            print(f'      {P}  upsilon {P[1]+6-P[2]}  k {m-P[4]}  j {m-P[4]-P[0]}  t {ts}  states {fmt_states(st)}')
        # variants
        _, r_eta = rest(m, eta=True)
        _, r_nodef = rest(m, defin=False)
        print(f'      variants: with eta bounds {len(r_eta)}, without h<=min(3k,3l),t<=k {len(r_nodef)}'
              f'  same sets: {set(r_eta) == set(res)}, {set(r_nodef) == set(res)}')
        # comparison with opus-familie-4m-yang2.md
        for variant in (['raw', 'none'] if m >= 11 else ['none']):
            fb, fr = familie_rest(m, variant)
            print(f'      familie.py {variant:4s}: base {len(fb)}, rest {len(fr)} slack {by_slack(fr)};'
                  f'  rest subset of ours: {set(fr) <= set(res)};  ours minus theirs: {sorted(set(res) - set(fr))}')
            if set(fr) - set(res):
                print(f'        theirs minus ours: {sorted(set(fr) - set(res))}')

def checks(m_from, m_to):
    bad = []
    for m in range(m_from, m_to + 1):
        base, res = rest(m)
        u = max((P[1] + 6 - P[2] for P in base), default=None)
        s_min = min((P[4] for P in base), default=None)
        if (m >= 16 and res) or (m >= 15 and (u is None or u > 2 or s_min < 2)):
            bad.append((m, len(res), u, s_min))
    print(f'checks m={m_from}..{m_to}: slack<=2 and s>=2 for all profiles of (ZB), rest empty for m>=16: {not bad}', bad)

if __name__ == '__main__':
    ms = [int(x) for x in sys.argv[1:]] or list(range(11, 16))
    main(ms)
    if not sys.argv[1:]:
        checks(15, 40)
        for m in (15, 16, 17):
            base, _ = rest(m)
            print(f'm={m}: (ZB)+(Lmin) slack {by_slack(base)}, min s {min(P[4] for P in base)}')
        print('mode fr:', {m: len(rest(m, mode='fr')[1]) for m in range(11, 16)},
              {m: sorted(rest(m, mode='fr')[1]) for m in (13, 14)})
        for mode in ('noRH', 'plain'):
            print(f'mode {mode}:', {m: sorted(rest(m, mode=mode)[1]) for m in (15, 16, 17)})

def attribution(ms):
    """for each profile of our rest that is not in the 'roh' rest of familie.py: why familie.py drops it."""
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(here, '..', 'opus-familie-4m-programme'))
    import familie as F
    for m in ms:
        _, res = rest(m)
        fb = F.base_fast(m, 'raw'); fr = F.rest_of(m, fb)
        C = F.conditions(m, 'raw')
        print(f'm={m}: ours {len(res)}, roh {len(fr)}')
        for P in sorted(set(res) - set(fr)):
            if P not in fb:
                r, s = P[0], P[4]
                fails = [c for c in F.ALL
                         if not any(C[c](*P, t) for t in range(min(m - s, r) + 1))]
                print(f'    {P}  not in roh base; single conditions failing for every t: {fails}')
            else:
                why = sorted({F.why_out(m, P, st) for st in F.states(m, P)})
                print(f'    {P}  in roh base; state tests of familie.py: {why}')

if __name__ == '__main__' and not sys.argv[1:]:
    attribution(range(11, 16))
