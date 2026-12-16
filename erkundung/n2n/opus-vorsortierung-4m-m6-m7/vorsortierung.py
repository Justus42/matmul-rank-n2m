"""Pre-sorting of the residue lists of <4,2,m> at length 6m+2 for m = 6, 7 (inventory, no proofs).

Starting point: erkundung/n2n/opus-restlisten-4m-klein-programme/restlisten.py (read only), which
itself uses opus-gegenlesung-familie-4m-programme/zaehlung.py (read only).  The residue there is
every profile whose old classification is not 'Z'.

New number tests, applied per state and sub-branch.  Tags (see the report, section 2):
  profile level, every state:
    BR2   delta = 2, j = 2  =>  l - rho <= 2(rho - 2)                       (A8-4 §4, A9-4 §5)
    RK    for each t (ZB/SPEC-t): a = s - (2t - (l-rho)); a >= 2  =>  m - t >= a + 5
          (RK7/RK+, A9-4 §6.3, A8-4 §5).  A profile falls if no t survives.
  Delta = 0 (constant R_z; FR and SV are already applied in restlisten.py):
    WS    root span d with 3m - l < 3d (STR), d <= rho - delta (SV),
          d >= 3(m - rho) + [j > 0]  (WS2/WS3, A9-1)
    STR   strict root bound 3m - l < 3d <= 3(rho - delta)  (4210 Schlupf eins §2.1, n' = 4)
    Q10/Q20  s = 1: m + l >= 10, s = 2: m + l >= 20 (Sym^2 X (x) D injective)  (A8-1, A9-1 §4.1)
  Delta = 1, per gamma in {0,1}, slice rank q (PZ: max(ceil(m/2), l+2m-4rho) <= q <= min(rho, l)),
  and t:
    NV    m - q < s (dim N_v < s)
    ZL    m - q = s and 4s > m (zero loss, FR-constant)
    VZ    q = rho and 4s > m
    CT    q = rho: e <= 2(2q - m) - g (A9-2/m9 §2.3); gamma = 0: e <= 2 (A8-2 §5);
          gamma = 1, dim S = 2: e <= 1 (runde3); e >= 1 since R_z is not constant
    HH    rho+ >= ceil(3m/4), rho <= rho+ <= rho + e, at q = rho GL gives rho+ <= rho + e - 1;
          e unbounded unless one of the bounds of CT applies          (A8-2 §5.1, HH9 1-2, GL)
  Delta = 1 branches carry dim S in {2, <=1}; counts in the output are per (q, t, dim S).
    S43   gamma = 0, m - q - s = 1, g - 1 > 2(2q - m), 4s > m               (A9-2 §4.3)
    SUP   q < rho, dim S = 2, 4s > m: support bound / RP / EXT             (old slack-one tools)
    SJ    l - rho = 2t  =>  t <= 2q - m; at t = 2q - m: g - [gamma = 0] >= 2t   (runde2 SJ)
  adapted or derived here (counted separately, second pass):
    AZ    Delta = 0, l - rho <= 1: Astra §4.1 count lemma on P = R_z, H = Y:
          l - rho = 0 => 3m - l <= d,  l - rho = 1 => 3m - l <= 2d, with d <= rho - delta
    VAR1  m = 6 only, 2q = m, rho - q = 1: g >= 5 falls, g = 4 forces R_z constant (falls),
          g = 3 survives                                                   (A8-2 §6.1, rank-one VAR)

Run from this directory:  python3 -I vorsortierung.py > ausgabe.txt                  (m = 6, 7)
                           python3 -I vorsortierung.py 8 9 > kalibrierung-m8-m9.txt  (comparison)
Labels of open states: (A) falls only in the second pass; (a), (b), (c) see presort().
"""
import os, sys
from collections import Counter, defaultdict

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', 'opus-restlisten-4m-klein-programme'))
sys.path.insert(1, os.path.join(here, '..', 'opus-gegenlesung-familie-4m-programme'))
sys.dont_write_bytecode = True
import restlisten as RL  # noqa: E402

ch = RL.ceil_half
GROUPS = defaultdict(lambda: defaultdict(list))


def ceil_div(a, b):
    return -(-a // b)


# ---------------------------------------------------------------- profile level

def br2(m, P):
    rho, l, h, delta, s = P
    j = m - s - rho
    return not (delta == 2 and j == 2 and l - rho > 2 * (rho - 2))


def rk_ts(m, P, ts):
    """t values that survive RK7/RK+."""
    rho, l, h, delta, s = P
    out = []
    for t in ts:
        a = s - (2 * t - (l - rho))
        if a >= 2 and m - t < a + 5:
            continue
        out.append(t)
    return out


# ---------------------------------------------------------------- Delta = 0

def ws_interval(m, P):
    rho, l, h, delta, s = P
    j = m - s - rho
    lo = max((3 * m - l) // 3 + 1, 3 * (m - rho) + (1 if j > 0 else 0))
    hi = rho - delta
    return lo, hi


def delta0(m, P, adapted=False):
    """returns list of failing tags (empty = survives)."""
    rho, l, h, delta, s = P
    tags = []
    if adapted:
        # derived here (marked 'hergeleitet' in the report): Astra §4.1 count lemma with P = R_z
        # constant, H = Y; dim P_{v,x} = l - rho; g = dim L = 3m - l; d <= rho - delta (SV)
        if l - rho == 0 and 3 * m - l > rho - delta:
            tags.append(f'AZ0(3m-l={3*m-l} <= d <= {rho-delta})')
        if l - rho == 1 and 3 * m - l > 2 * (rho - delta):
            tags.append(f'AZ1(3m-l={3*m-l} <= 2d <= {2*(rho-delta)})')
    lo, hi = ws_interval(m, P)
    if (3 * m - l) // 3 + 1 > hi:
        tags.append(f'STR(3m-l={3*m-l} < 3d <= {3*hi})')
    elif lo > hi:
        tags.append(f'WS(d in [{lo},{hi}])')
    if s >= 1 and m + l < 10 * s:
        tags.append(f'Q{10*s}(m+l={m+l})')
    return tags


# ---------------------------------------------------------------- Delta = 1

def qrange(m, P):
    rho, l = P[0], P[1]
    return range(max(ch(m), l + 2 * m - 4 * rho, 0), min(rho, l) + 1)


def e_bound(m, P, q, gamma, dS):
    """upper bound for e: CT at q = rho, e <= 2 at gamma = 0, e <= 1 at gamma = 1 with
    dim S = 2 (runde3 §3); None = unbounded."""
    rho, l = P[0], P[1]
    g = l - q
    bs = []
    if q == rho:
        bs.append(2 * (2 * q - m) - g)
    if gamma == 0:
        bs.append(2)
    if gamma == 1 and dS == 2:
        bs.append(1)
    return min(bs) if bs else None


def delta1_branch(m, P, gamma, q, t, dS, adapted):
    """tag of the first test that removes the branch (q, t, dim S = 2 / <= 1 both),
    or None.  Returns (tag_or_None, note)."""
    rho, l, h, delta, s = P
    g, J0 = l - q, 2 * q - m
    if m - q < s:
        return 'NV', ''
    if m - q == s and 4 * s > m:
        return 'ZL', ''
    if q == rho and 4 * s > m:
        return 'VZ', ''
    eb = e_bound(m, P, q, gamma, dS)
    if eb is not None and eb < 1:
        return 'CT', f'e<={eb}'
    hh = ceil_div(3 * m, 4)
    if eb is not None:
        top = rho + eb - (1 if q == rho else 0)
        if top < hh:
            return 'HH', f'rho+<={top}<{hh}'
    if gamma == 0 and m - q - s == 1 and g - 1 > 2 * J0 and 4 * s > m:
        return 'S43', ''
    # SJ
    if l - rho == 2 * t:
        if t > J0:
            return 'SJ', f't={t}>2q-m={J0}'
        if t == J0 and g - (1 if gamma == 0 else 0) < 2 * t:
            return 'SJ=', f'g-[gamma=0]={g - (1 if gamma == 0 else 0)}<2t={2*t}'
    if adapted and m == 6 and 2 * q == m and rho - q == 1:
        if g >= 4:
            return 'VAR1', f'g={g}'
    return None, ''


def sup_closed(m, P, q):
    """old slack-one support bound / RP / EXT on q < rho; needs dim S = 2 and 4s > m."""
    rho, l, h, delta, s = P
    if q == rho or 4 * s <= m:
        return False
    g, J0 = l - q, 2 * q - m
    d = m - q - s
    cap = 2 * d + J0
    if ch(g) > cap:
        return True
    return ch(g) == cap and g - 1 > J0 + 2 * (d - 1)


def delta1(m, P, gamma, ts, adapted):
    """surviving (q, t, dimS) branches and the tag counter of removed ones."""
    surv, why = [], Counter()
    for q in qrange(m, P):
        for t in ts:
            for dS in (2, 1):
                tag, note = delta1_branch(m, P, gamma, q, t, dS, adapted)
                if tag:
                    why[tag] += 1
                    continue
                if dS == 2 and gamma == 1 and q < rho_of(P) and 4 * P[4] > m:
                    why['RP-B'] += 1          # gamma = 1, dim S = 2: B_z constant, D(v) constant
                    continue
                if dS == 2 and sup_closed(m, P, q):
                    why['SUP'] += 1
                    continue
                surv.append((q, t, dS))
    return surv, why


def rho_of(P):
    return P[0]


# ---------------------------------------------------------------- per profile

def analyse(m, row, adapted):
    P = row['P']
    rho, l, h, delta, s = P
    ts0 = row['ts']
    res = dict(P=P, prof=[], states=[])
    if not br2(m, P):
        res['prof'].append('BR2')
    ts = rk_ts(m, P, ts0)
    if not ts:
        res['prof'].append('RK')
    if res['prof']:
        return res
    for st in row['st2']:
        D, gm, ep = st
        if D == 0:
            tags = delta0(m, P, adapted)
            res['states'].append((st, 'falls' if tags else 'open', ','.join(tags), []))
        elif D == 1:
            surv, why = delta1(m, P, gm, ts, adapted)
            res['states'].append((st, 'open' if surv else 'falls',
                                  ','.join(f'{k}:{v}' for k, v in sorted(why.items())), surv))
        else:
            res['states'].append((st, 'open', '', []))
    return res


# ---------------------------------------------------------------- pre-sorting of open states
# a = an existing argument probably transfers, b = common hurdle of m = 8/9 where an Astra lemma
# probably applies, c = a tool is missing.  This is the assessment of the report, written as code
# so that every open state gets exactly one label; it proves nothing.

def gaps(P, ts):
    rho, l = P[0], P[1]
    return sorted({2 * t - (l - rho) for t in ts})


def presort(m, P, st, surv, ts):
    rho, l, h, delta, s = P
    j = m - s - rho
    u = l + 6 - h
    D, gm, ep = st
    if D == 0:
        if s == 1 and delta == 0 and rho == m - 1:
            gp = gaps(P, ts)
            if gp == [0] and l - rho >= 2:
                return 'a', 'K1-eq: constant, l-rho=2t (antigravity konstant, Nr. 1)'
            if max(gp) <= 1:
                return 'b', f'K1-hyp: constant, gaps 2t-(l-rho) in {gp} (Astra §5, Q10 fibre)'
            return 'c', f'K1-wide: constant, gaps {gp} (fibre not a hyperplane of U(x)K_U)'
        if s == 0:
            return 'c', f'K0: constant, s = 0 (no Q10, no FR contradiction), delta={delta}'
        return 'c', 'K-other'
    if D == 1:
        qs = sorted({q for q, t, d in surv})
        tt = sorted({t for q, t, d in surv})
        if j == 0 and s == 2:
            if gm == 1:
                return 'a', 'S2-g1: j=0, s=2, gamma=1 (antigravity m8 Nr. 5-7, branch gamma=1)'
            return 'b', 'S2-g0: j=0, s=2, gamma=0, moving two-kernel (Astra §2.1, dim ker E <= 2)'
        labs = {}
        for q, t, d in surv:
            if l - rho == 2 * t and q == rho and t == 1:
                labs[(q, t)] = 'a'          # SPEC-t at t = 1, g = 2t (antigravity m8 Nr. 3)
            elif t >= 1 and l - rho == 2 * t and 2 * q - m == t:
                labs[(q, t)] = 'b'          # X* (x) J0 in R^c (SJ equality), Astra §4.2
            else:
                labs[(q, t)] = 'c'
        worst = max(labs.values())
        br = ' '.join(f'q{q}t{t}:{c}' for (q, t), c in sorted(labs.items()))
        grp = 'D1' if delta >= 1 else 'S1'
        return worst, (f'{grp}-{worst}: delta={delta}, s={s}, l-rho={l-rho}; branches {br} '
                       '(a: SPEC-t t=1 at q=rho; b: l-rho=2t=2(2q-m), Astra §4.2; c: none)')
    if D == 2:
        if u == 2:
            dst = [x for x in [st] if x[0] == 2]
            if delta == 1 and j == 2:
                ok, txt = RL.kl_pattern(m, P, dst)
            elif delta == 1 and j == 1:
                ok, txt = RL.sl_pattern(m, P, dst)
            elif delta == 2:
                ok, txt = RL.plane_pattern(m, P, dst)
            else:
                ok, txt = False, f'delta={delta}, j={j}: no saturated pattern'
            return ('a' if ok else 'c'), ('SAT2: ' if ok else 'SAT2-open: ') + txt
        return 'c', f'UNSAT2: Delta=2 < upsilon={u} (no saturation)'
    return 'c', f'D{D}: Delta >= 3 (no Lemma 2 replacement)'


def kind(m, P):
    rho, l, h, delta, s = P
    return dict(j=m - s - rho, u=l + 6 - h, kap=3 * rho - h)


def run(m, adapted):
    base, rows = RL.residue(m)
    out = []
    for row in rows:
        c, txt = RL.classify(m, row)
        if c == 'Z':
            continue
        out.append((row, c, txt, analyse(m, row, adapted)))
    return out


def fmt_state(st):
    D, g, e = st
    return f'D{D}' if D >= 3 else f'D{D}g{g}e{e}'


def report(m):
    print(f'================ m = {m}, length {6*m+2}')
    lit = run(m, False)
    ada = {r[0]['P']: r[3] for r in run(m, True)}
    cnt = Counter()
    for row, c, txt, an in lit:
        P = row['P']
        k = kind(m, P)
        an2 = ada[P]
        def status(a):
            if a['prof']:
                return 'falls'
            return 'open' if any(x[1] == 'open' for x in a['states']) else 'falls'
        s1, s2 = status(an), status(an2)
        cnt['profiles'] += 1
        cnt['states'] += len(row['st2'])
        cnt[f'lit-{s1}'] += 1
        cnt[f'ada-{s2}'] += 1
        if not an['prof']:
            for st, v, tg, surv in an['states']:
                cnt[f'st-lit-{v}'] += 1
        else:
            cnt['st-lit-falls'] += len(row['st2'])
        if not an2['prof']:
            for st, v, tg, surv in an2['states']:
                cnt[f'st-ada-{v}'] += 1
        else:
            cnt['st-ada-falls'] += len(row['st2'])
        print(f'{P} j={k["j"]} ups={k["u"]} kappa={k["kap"]} ts={row["ts"]} old={c}  lit={s1} ada={s2}')
        if an['prof']:
            print(f'    profile: {",".join(an["prof"])}')
            continue
        for (st, v, tg, surv), (_, v2, tg2, surv2) in zip(an['states'], an2['states']):
            sv = sorted({(q, t) for q, t, d in surv})
            dsv = sorted({d for q, t, d in surv})
            extra = '' if (v2 == v and tg2 == tg) else f'   [adapted: {v2} {tg2}]'
            lab = ''
            if v == 'open' and (v2 == 'falls' or an2['prof']):
                lab = '\n              -> (A) falls only in the second pass (adapted / derived here)'
                cnt['class-A'] += 1
                GROUPS[m][('A', '+'.join(sorted({x.split(':')[0].split('(')[0] for x in tg2.split(',') if x})))].append((P, fmt_state(st)))
            elif v == 'open':
                cl, why = presort(m, P, st, surv, rk_ts(m, P, row['ts']))
                lab = f'\n              -> ({cl}) {why}'
                cnt[f'class-{cl}'] += 1
                GROUPS[m][(cl, why.split(':')[0])].append((P, fmt_state(st)))
            print(f'    {fmt_state(st):9s} {v:5s} {tg}'
                  + (f'  surv(q,t)={sv} dimS={dsv}' if surv else '') + extra + lab)
    print(f'-- m = {m}: ' + ', '.join(f'{k}={v}' for k, v in sorted(cnt.items())))
    print()


if __name__ == '__main__':
    ms = [int(a) for a in sys.argv[1:]] or [6, 7]
    for m in ms:
        report(m)
    for m in ms:
        print(f'================ open states by class and group, m = {m}')
        for key in sorted(GROUPS[m]):
            L = GROUPS[m][key]
            print(f'({key[0]}) {key[1]}: {len(L)} states, {len({P for P, _ in L})} profiles')
            for P, x in L:
                print(f'      {P} {x}')
        print()
